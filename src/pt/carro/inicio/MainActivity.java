package pt.carro.inicio;

import android.Manifest;
import android.app.Activity;
import android.app.UiModeManager;
import android.bluetooth.BluetoothAdapter;
import android.content.*;
import android.content.pm.*;
import android.content.res.Configuration;
import android.database.ContentObserver;
import android.database.Cursor;
import android.graphics.*;
import android.graphics.drawable.Drawable;
import android.location.*;
import android.media.AudioManager;
import android.media.session.MediaController;
import android.net.*;
import android.os.*;
import android.provider.Settings;
import android.util.DisplayMetrics;
import android.view.*;
import android.webkit.*;
import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.text.Collator;
import java.util.*;
import org.json.*;

public class MainActivity extends Activity implements LocationListener {
    static volatile boolean visible;
    private static final String ORIGIN = "https://rumo.local/";
    private static final List<String> CONTA = Arrays.asList("identitytoolkit.googleapis.com", "securetoken.googleapis.com", "firestore.googleapis.com");
    private WebView web;
    private AudioManager am;
    private LocationManager lm;
    private final Handler h = new Handler(Looper.getMainLooper());
    private ValueCallback<Uri[]> picker;
    private volatile Location loc;
    private volatile long locAt;
    private volatile int sats;
    private final LinkedList<String> log = new LinkedList<>();
    private final Map<Integer, Integer> vols = new HashMap<>();
    private static final int[] STREAMS = {AudioManager.STREAM_MUSIC, AudioManager.STREAM_SYSTEM, AudioManager.STREAM_RING, AudioManager.STREAM_NOTIFICATION, AudioManager.STREAM_ALARM, AudioManager.STREAM_VOICE_CALL};
    private static final String[] NAMES = {"música", "sistema", "toque", "notificação", "alarme", "chamada"};
    private GnssStatus.Callback gnss;
    private ContentObserver obs;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        am = (AudioManager) getSystemService(AUDIO_SERVICE);
        lm = (LocationManager) getSystemService(LOCATION_SERVICE);
        moved = getPreferences(MODE_PRIVATE).getLong("moved", 0);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        createWeb();
        obs = new ContentObserver(h) {
            @Override public void onChange(boolean self, Uri u) {
                if (u == null) return;
                String v = "?";
                try (Cursor c = getContentResolver().query(u, new String[]{"value"}, null, null, null)) { if (c != null && c.moveToFirst()) v = c.getString(0); } catch (Exception ignored) { }
                note("definição " + u.getPath() + " = " + v);
            }
        };
        for (Uri u : new Uri[]{Settings.System.CONTENT_URI, Settings.Global.CONTENT_URI, Settings.Secure.CONTENT_URI})
            try { getContentResolver().registerContentObserver(u, true, obs); } catch (Exception ignored) { }
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED)
            requestPermissions(new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION}, 1);
    }

    private void createWeb() {
        web = new WebView(this);
        web.setBackgroundColor(0xFF0B0C10);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setTextZoom(100);
        s.setAllowFileAccess(false); s.setAllowContentAccess(false);
        web.addJavascriptInterface(new Bridge(), "Rumo");
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return serve(r.getUrl()); }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !r.getUrl().toString().startsWith(ORIGIN); }
            @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) { v.destroy(); createWeb(); return true; }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (picker != null) picker.onReceiveValue(null);
                picker = cb;
                try { startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType("image/*"), 7); }
                catch (Exception e) { picker = null; cb.onReceiveValue(null); js("say('Este rádio não tem seletor de imagens');draw()"); }
                return true;
            }
        });
        setContentView(web);
        web.loadUrl(ORIGIN + "index.html");
    }

    /** A página e os ícones são servidos daqui; além da conta, tudo o resto é recusado. */
    private WebResourceResponse serve(Uri u) {
        try {
            String p = u.getPath() == null ? "" : u.getPath();
            // a conta do Norteo: só estes três endereços saem para a internet
            if ("https".equals(u.getScheme()) && CONTA.contains(u.getHost())) return null;
            if ("rumo.local".equals(u.getHost())) {
                if (p.equals("/index.html")) return new WebResourceResponse("text/html", "utf-8", getAssets().open("index.html"));
                if (p.equals("/saira.woff2")) return new WebResourceResponse("font/woff2", null, getAssets().open("saira.woff2"));
                if (p.startsWith("/icon/")) return new WebResourceResponse("image/png", null, new ByteArrayInputStream(icon(p.substring(6))));
                if (p.equals("/art")) { MediaService m = MediaService.self; byte[] a = m == null ? null : m.artBytes(); if (a != null) return new WebResourceResponse("image/jpeg", null, new ByteArrayInputStream(a)); }
            }
        } catch (Exception ignored) { }
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
    }
    private byte[] icon(String comp) throws Exception {
        ComponentName c = ComponentName.unflattenFromString(comp);
        Drawable d = getPackageManager().getActivityIcon(c);
        Bitmap b = Bitmap.createBitmap(144, 144, Bitmap.Config.ARGB_8888);
        d.setBounds(0, 0, 144, 144); d.draw(new Canvas(b));
        ByteArrayOutputStream o = new ByteArrayOutputStream(); b.compress(Bitmap.CompressFormat.PNG, 100, o);
        return o.toByteArray();
    }

    private void js(String s) { h.post(() -> { if (web != null) web.evaluateJavascript(s, null); }); }
    private void note(String s) {
        synchronized (log) { log.addFirst(new java.text.SimpleDateFormat("HH:mm:ss", Locale.ROOT).format(new Date()) + "  " + s); while (log.size() > 40) log.removeLast(); }
    }

    private final Runnable tick = new Runnable() {
        @Override public void run() {
            for (int i = 0; i < STREAMS.length; i++) try {
                int v = am.getStreamVolume(STREAMS[i]); Integer old = vols.put(i, v);
                if (old != null && old != v) { note("volume " + NAMES[i] + ": " + old + " → " + v); if (i == 0) js("onVol(" + v + "," + am.getStreamMaxVolume(STREAMS[0]) + ")"); }
            } catch (Exception ignored) { }
            h.postDelayed(this, 200);
        }
    };

    @Override protected void onResume() { super.onResume(); visible = true; web.onResume(); full(); vols.clear(); h.removeCallbacks(tick); h.post(tick); gps(); js("window.refresh&&refresh()"); }
    @Override protected void onPause() { visible = false; h.removeCallbacks(tick); web.onPause(); super.onPause(); }
    @Override protected void onDestroy() { getContentResolver().unregisterContentObserver(obs); stopGps(); stopService(new Intent(this, TripService.class)); web.destroy(); super.onDestroy(); }
    @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); js("window.goHome&&goHome()"); }
    @Override public void onBackPressed() { js("window.goHome&&goHome()"); }
    @Override public void onWindowFocusChanged(boolean f) { if (f) full(); }
    private void full() {
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
    @Override public boolean dispatchKeyEvent(KeyEvent e) {
        if (e.getAction() == KeyEvent.ACTION_DOWN) note("tecla " + KeyEvent.keyCodeToString(e.getKeyCode()) + " (scan " + e.getScanCode() + ")");
        return super.dispatchKeyEvent(e);
    }
    @Override protected void onActivityResult(int q, int r, Intent d) {
        if (q == 7 && picker != null) { picker.onReceiveValue(r == RESULT_OK && d != null && d.getData() != null ? new Uri[]{d.getData()} : null); picker = null; }
    }
    @Override public void onRequestPermissionsResult(int q, String[] p, int[] g) { gps(); js("window.refresh&&refresh()"); }

    // ---- GPS
    private void gps() {
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED || gnss != null) return;
        try {
            lm.requestLocationUpdates(LocationManager.GPS_PROVIDER, 500, 0, this);
            gnss = new GnssStatus.Callback() {
                @Override public void onSatelliteStatusChanged(GnssStatus s) { int n = 0; for (int i = 0; i < s.getSatelliteCount(); i++) if (s.usedInFix(i)) n++; sats = n; }
            };
            lm.registerGnssStatusCallback(gnss, h);
            Intent t = new Intent(this, TripService.class);
            if (Build.VERSION.SDK_INT >= 26) startForegroundService(t); else startService(t);
        } catch (Exception e) { note("GPS: " + e.getMessage()); }
    }
    private void stopGps() { try { lm.removeUpdates(this); if (gnss != null) lm.unregisterGnssStatusCallback(gnss); } catch (Exception ignored) { } gnss = null; }
    // ---- viagem: distância (km), tempo e tempo em andamento (s), máxima (km/h)
    private volatile double km, secs, moving, max;
    private volatile long moved;
    private long lastFix, lastSave;
    private void trip(Location l) {
        double v = l.hasSpeed() ? l.getSpeed() * 3.6 : 0; if (v < 1.5) v = 0;
        double dt = lastFix == 0 ? 0 : (l.getElapsedRealtimeNanos() - lastFix) / 1e9;
        lastFix = l.getElapsedRealtimeNanos();
        if (dt > 0 && dt < 10) { secs += dt; if (v > 0) { km += v * dt / 3600; moving += dt; max = Math.max(max, v); } }
        long now = System.currentTimeMillis();
        if (v > 5) { moved = now; if (now - lastSave > 15000) { lastSave = now; getPreferences(MODE_PRIVATE).edit().putLong("moved", now).apply(); } }
    }
    @Override public void onLocationChanged(Location l) { trip(l); loc = l; locAt = SystemClock.elapsedRealtime(); js("window.onGps&&onGps(" + (l.hasSpeed() ? l.getSpeed() * 3.6 : 0) + "," + (l.hasBearing() ? l.getBearing() : -1) + ")"); }
    @Override public void onStatusChanged(String p, int s, Bundle b) { }
    @Override public void onProviderEnabled(String p) { }
    @Override public void onProviderDisabled(String p) { }

    private void open(Intent i, String fail) {
        h.post(() -> { try { startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { js("say(" + JSONObject.quote(fail) + ");draw()"); } });
    }

    public class Bridge {
        @JavascriptInterface public String apps() {
            PackageManager pm = getPackageManager();
            List<ResolveInfo> l = pm.queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0);
            List<String[]> r = new ArrayList<>();
            for (ResolveInfo i : l) if (!i.activityInfo.packageName.equals(getPackageName()))
                r.add(new String[]{String.valueOf(i.loadLabel(pm)), new ComponentName(i.activityInfo.packageName, i.activityInfo.name).flattenToShortString()});
            Collator c = Collator.getInstance(); Collections.sort(r, (a, b) -> c.compare(a[0], b[0]));
            JSONArray a = new JSONArray(); for (String[] x : r) a.put(new JSONArray(Arrays.asList(x)));
            return a.toString();
        }
        @JavascriptInterface public void launch(String comp) {
            ComponentName c = ComponentName.unflattenFromString(comp);
            if (c != null) open(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setComponent(c).addFlags(Intent.FLAG_ACTIVITY_RESET_TASK_IF_NEEDED), "Não consegui abrir a app");
        }
        @JavascriptInterface public String state() {
            JSONObject o = new JSONObject();
            try {
                MediaService m = MediaService.self;
                o.put("listener", m != null).put("notif", m == null ? 0 : m.count());
                JSONObject md = m == null ? null : m.media(); if (md != null) o.put("media", md);
                o.put("gps", checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED);
                o.put("fix", loc != null && SystemClock.elapsedRealtime() - locAt < 5000).put("sats", sats);
                o.put("mov", moved).put("trip", new JSONObject().put("d", km).put("t", secs).put("m", moving).put("max", max));
                o.put("overlay", Settings.canDrawOverlays(MainActivity.this));
                ResolveInfo hr = getPackageManager().resolveActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), PackageManager.MATCH_DEFAULT_ONLY);
                o.put("home", hr != null && getPackageName().equals(hr.activityInfo.packageName));
                BluetoothAdapter bt = BluetoothAdapter.getDefaultAdapter(); o.put("bt", bt != null && bt.isEnabled());
                ConnectivityManager cm = (ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE);
                NetworkCapabilities n = cm.getNetworkCapabilities(cm.getActiveNetwork());
                o.put("net", n == null ? "" : n.hasTransport(NetworkCapabilities.TRANSPORT_WIFI) ? "Wi-Fi" : n.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR) ? "Dados" : "Rede");
            } catch (Exception e) { note("estado: " + e); }
            return o.toString();
        }
        @JavascriptInterface public void media(String k) {
            h.post(() -> {
                MediaService m = MediaService.self; MediaController c = m == null ? null : m.controller();
                if (c != null) {
                    MediaController.TransportControls t = c.getTransportControls();
                    if (k.equals("next")) t.skipToNext(); else if (k.equals("prev")) t.skipToPrevious(); else if (MediaService.playing(c)) t.pause(); else t.play();
                } else {
                    int kc = k.equals("next") ? KeyEvent.KEYCODE_MEDIA_NEXT : k.equals("prev") ? KeyEvent.KEYCODE_MEDIA_PREVIOUS : KeyEvent.KEYCODE_MEDIA_PLAY_PAUSE;
                    am.dispatchMediaKeyEvent(new KeyEvent(KeyEvent.ACTION_DOWN, kc)); am.dispatchMediaKeyEvent(new KeyEvent(KeyEvent.ACTION_UP, kc));
                }
            });
        }
        @JavascriptInterface public void resetTrip() { km = secs = moving = max = 0; }
        @JavascriptInterface public void sys(String k) {
            Uri me = Uri.parse("package:" + getPackageName());
            switch (k) {
                case "home": open(new Intent(Settings.ACTION_HOME_SETTINGS), "Procura Ecrã principal nas definições do rádio"); break;
                case "listener": open(new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS), "Este rádio não tem esse menu"); break;
                case "overlay": open(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, me), "Este rádio não tem esse menu"); break;
                case "gps": open(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, me), "Este rádio não tem esse menu"); break;
                case "voice": open(new Intent(Intent.ACTION_VOICE_COMMAND), "Não há assistente de voz neste rádio"); break;
                case "settings": open(new Intent(Settings.ACTION_SETTINGS), "Não consegui abrir as definições"); break;
            }
        }
        /** Diagnóstico para fotografar: aparelho, volumes e últimos sinais recebidos. */
        @JavascriptInterface public String diag() {
            JSONArray a = new JSONArray();
            DisplayMetrics d = new DisplayMetrics(); getWindowManager().getDefaultDisplay().getRealMetrics(d);
            a.put(Build.MANUFACTURER + " " + Build.MODEL + " · Android " + Build.VERSION.RELEASE + " · " + d.widthPixels + "×" + d.heightPixels + " · " + d.densityDpi + " dpi");
            PackageInfo w = Build.VERSION.SDK_INT >= 26 ? WebView.getCurrentWebViewPackage() : null;
            a.put("WebView " + (w == null ? "?" : w.versionName) + " · " + Build.DISPLAY);
            StringBuilder s = new StringBuilder("Volumes: ");
            for (int i = 0; i < STREAMS.length; i++) try { s.append(NAMES[i]).append(' ').append(am.getStreamVolume(STREAMS[i])).append('/').append(am.getStreamMaxVolume(STREAMS[i])).append("  "); } catch (Exception ignored) { }
            a.put(s.toString().trim());
            synchronized (log) { for (String x : log) a.put(x); }
            return a.toString();
        }
        /** Meteorologia do Open-Meteo, com a posição arredondada a cerca de 1 km. */
        @JavascriptInterface public void weather() {
            Location l = loc;
            if (l == null && checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED)
                for (String p : lm.getProviders(true)) try { if (l == null) l = lm.getLastKnownLocation(p); } catch (Exception ignored) { }
            if (l == null) return;
            final String u = String.format(Locale.ROOT, "https://api.open-meteo.com/v1/forecast?latitude=%.2f&longitude=%.2f&current=temperature_2m,weather_code&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto&forecast_days=4", l.getLatitude(), l.getLongitude());
            new Thread(() -> {
                HttpURLConnection c = null;
                try {
                    c = (HttpURLConnection) new URL(u).openConnection(); c.setConnectTimeout(10000); c.setReadTimeout(10000);
                    ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[4096]; int n;
                    try (InputStream i = c.getInputStream()) { while ((n = i.read(b)) > 0) o.write(b, 0, n); }
                    js("onWeather(" + new JSONObject(o.toString("UTF-8")) + ")");
                } catch (Exception e) { note("meteorologia: " + e.getMessage()); }
                finally { if (c != null) c.disconnect(); }
            }).start();
        }
    }
}
