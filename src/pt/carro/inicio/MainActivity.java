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
    private Mapa mapa;
    private AudioManager am;
    private LocationManager lm;
    private final Handler h = new Handler(Looper.getMainLooper());
    private ValueCallback<Uri[]> picker;
    private volatile Location loc;
    private volatile long locAt;
    private volatile int sats;
    private final LinkedList<String> log = new LinkedList<>();
    private final Map<Integer, Integer> vols = new HashMap<>();
    private static final int[] STREAMS = {AudioManager.STREAM_MUSIC, AudioManager.STREAM_SYSTEM, AudioManager.STREAM_RING, AudioManager.STREAM_NOTIFICATION, AudioManager.STREAM_ALARM, AudioManager.STREAM_VOICE_CALL, 6, 7, 8, 9, 10, 11};
    private static final String[] NAMES = {"música", "sistema", "toque", "notificação", "alarme", "chamada", "canal 6", "canal 7", "canal 8", "canal 9", "canal 10", "canal 11"};
    private GnssStatus.Callback gnss;
    private ContentObserver obs;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        am = (AudioManager) getSystemService(AUDIO_SERVICE);
        lm = (LocationManager) getSystemService(LOCATION_SERVICE);
        moved = getPreferences(MODE_PRIVATE).getLong("moved", 0);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        createWeb();
        IntentFilter q = new IntentFilter();
        for (String x : AVISOS) q.addAction(x);
        ouvirAvisos(q);
        new Thread(() -> {
            VolumeCarro.procurar();
            java.util.Set<String> s;
            try { s = VolumeCarro.avisos(getApplicationContext()); } catch (RuntimeException e) { note("avisos do rádio: " + e.getMessage()); return; }
            nAvisos = s.size();
            IntentFilter f = new IntentFilter();
            for (String x : s) if (!java.util.Arrays.asList(AVISOS).contains(x)) f.addAction(x);
            if (f.countActions() > 0) h.post(() -> { if (!isDestroyed()) ouvirAvisos(f); });
        }).start();
        IntentFilter t = new IntentFilter(Intent.ACTION_SCREEN_OFF); t.addAction(Intent.ACTION_SCREEN_ON); registerReceiver(ecra, t);
        note("app aberta, " + SystemClock.elapsedRealtime() / 1000 + " s depois de o rádio arrancar");
        IntentFilter r = new IntentFilter(Versao.RESULTADO);
        if (Build.VERSION.SDK_INT >= 33) registerReceiver(instalador, r, RECEIVER_NOT_EXPORTED); else registerReceiver(instalador, r);
        obs = new ContentObserver(h) {
            @Override public void onChange(boolean self, Uri u) {
                if (u == null) return;
                String v = "?";
                try (Cursor c = getContentResolver().query(u, new String[]{"value"}, null, null, null)) { if (c != null && c.moveToFirst()) v = c.getString(0); } catch (Exception ignored) { }
                note("definição " + u.getPath() + " = " + v);
                String k = u.getLastPathSegment();
                // as "volume_..." são do próprio Android e já se veem nos canais
                if (k != null && k.toLowerCase(Locale.ROOT).contains("vol") && !k.startsWith("volume_") && v != null && v.matches("\\d{1,3}")) externo(Integer.parseInt(v));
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
        if (mapa != null) mapa.fechar();
        android.widget.FrameLayout f = new android.widget.FrameLayout(this); mapa = new Mapa(this, f);
        caixa = f; capa = null; carregado = false; porCapa(); capaAt = SystemClock.elapsedRealtime();
        setContentView(f);
        // o motor da internet só entra depois de o símbolo estar no ecrã, para não haver um instante preto
        WebView w = web;
        h.postDelayed(() -> { if (isDestroyed() || w != web) return; f.addView(w, 0); w.loadUrl(ORIGIN + "index.html"); }, 60);
        h.postDelayed(tirarCapa, 45000); // se o ecrã nunca avisar, a capa sai na mesma
    }

    /** Símbolo do OnHorizon enquanto o ecrã abre. Um toque tira-o, se o ecrã já estiver pronto. */
    private View capa;
    private long capaAt;
    private boolean acende = true;
    private final Runnable tirarCapa = () -> {
        View v = capa; if (v == null) return; capa = null;
        if (acende) js("window.acender&&acender()"); // o fundo Marca em luz acende aos poucos
        v.animate().alpha(0).setDuration(350).withEndAction(() -> { if (v.getParent() != null) ((android.view.ViewGroup) v.getParent()).removeView(v); }).start();
    };

    // ---- quando o carro se desliga, muitos rádios só adormecem: ao acordar a app já está aberta, e o símbolo tem de ser posto outra vez
    private android.widget.FrameLayout caixa;
    private boolean carregado;
    private static final long SIMBOLO = 6000;
    private long apagadoAt, sono = SystemClock.elapsedRealtime() - SystemClock.uptimeMillis();
    private void porCapa() {
        if (capa != null || caixa == null) return;
        capa = new View(this); capa.setBackgroundResource(R.drawable.arranque); caixa.addView(capa);
        capa.setOnClickListener(v -> { if (carregado) { h.removeCallbacks(tirarCapa); tirarCapa.run(); } });
    }
    private void acordou(long parado) {
        apagadoAt = 0; note("ecrã ligado ao fim de " + parado / 1000 + " s");
        if (!carregado) return; // ainda a abrir: a capa sai quando a página estiver pronta
        acende = parado > 15000;
        if (acende) porCapa();
        h.removeCallbacks(tirarCapa); h.postDelayed(tirarCapa, parado > 15000 ? SIMBOLO : 0);
    }
    /** O relógio que não para a dormir ganha avanço ao outro: a diferença é o tempo que o rádio dormiu. */
    private void verSono() {
        long d = SystemClock.elapsedRealtime() - SystemClock.uptimeMillis(), dormiu = d - sono; sono = d;
        if (apagadoAt > 0) { if (getSystemService(android.os.PowerManager.class).isInteractive()) acordou(SystemClock.elapsedRealtime() - apagadoAt); }
        else if (dormiu > 15000) acordou(dormiu);
    }
    private final android.content.BroadcastReceiver ecra = new android.content.BroadcastReceiver() {
        @Override public void onReceive(android.content.Context c, Intent i) {
            if (Intent.ACTION_SCREEN_OFF.equals(i.getAction())) { dizerLugar(); apagadoAt = SystemClock.elapsedRealtime(); h.removeCallbacks(tirarCapa); porCapa(); }
            else verSono();
        }
    };

    /** A página e os ícones são servidos daqui; além da conta, tudo o resto é recusado. */
    private WebResourceResponse serve(Uri u) {
        try {
            String p = u.getPath() == null ? "" : u.getPath();
            // a conta do Norteo: só estes três endereços saem para a internet
            if ("https".equals(u.getScheme()) && CONTA.contains(u.getHost())) return null;
            if ("rumo.local".equals(u.getHost())) {
                if (p.equals("/index.html")) return new WebResourceResponse("text/html", "utf-8", getAssets().open("index.html"));
                if (p.matches("/[a-z]+\\.woff2")) return new WebResourceResponse("font/woff2", null, getAssets().open(p.substring(1)));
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

    // ---- volume mudado fora dos canais do Android: definições do rádio ou avisos do fabricante. Só serve para mostrar a barra.
    // Os nomes do fabricante são tentativas: não há documentação, e os que não existirem nunca chegam.
    private static final String[] AVISOS = {"android.media.VOLUME_CHANGED_ACTION", "android.media.MASTER_VOLUME_CHANGED_ACTION", "android.media.STREAM_MUTE_CHANGED_ACTION", "android.media.MASTER_MUTE_CHANGED_ACTION",
        "com.microntek.VOLUME_CHANGED", "com.microntek.VOLUME_SET", "com.microntek.irkeyDown", "com.microntek.irkeyUp", "com.nwd.action.ACTION_VOLUME_CHANGED", "com.syu.volume.changed"};
    private volatile int nAvisos = -1;
    private void ouvirAvisos(IntentFilter q) {
        try { if (Build.VERSION.SDK_INT >= 33) registerReceiver(avisos, q, RECEIVER_EXPORTED); else registerReceiver(avisos, q); } catch (RuntimeException e) { note("avisos: " + e.getMessage()); }
    }
    private final VolumeCarro carro = new VolumeCarro();
    private int topo = 30;
    private void externo(int v) {
        topo = Math.max(topo, v > 40 ? 100 : v > 30 ? 40 : 30);
        if (visible) js("window.onVol&&onVol(" + v + "," + topo + ")"); else TripService.volume(v, topo);
    }
    private final android.content.BroadcastReceiver avisos = new android.content.BroadcastReceiver() {
        @Override public void onReceive(android.content.Context c, Intent i) {
            StringBuilder s = new StringBuilder(); int achado = -1;
            try {
                Bundle b = i.getExtras();
                if (b != null) for (String k : b.keySet()) {
                    Object o = b.get(k); s.append(' ').append(k.substring(k.lastIndexOf('.') + 1)).append('=').append(o);
                    if (o instanceof Integer && k.toLowerCase(Locale.ROOT).contains("vol") && (Integer) o >= 0 && (Integer) o <= 100) achado = (Integer) o;
                }
            } catch (RuntimeException e) { s.append(" ilegível"); }
            String a = String.valueOf(i.getAction());
            // este é o aviso do próprio Android: os canais já o mostram
            if (!a.equals("android.media.VOLUME_CHANGED_ACTION")) note("aviso " + a.substring(a.lastIndexOf('.') + 1) + s);
            if (achado >= 0 && !a.startsWith("android.media.")) externo(achado);
        }
    };
    // ---- só com o Diagnóstico aberto: propriedades do sistema que mudam quando se mexe no volume
    private Map<String, String> props; private volatile long propsAt; private volatile boolean aLer;
    private void lerProps() {
        long t = SystemClock.elapsedRealtime();
        if (aLer) return;
        if (t - propsAt > 5000) props = null;
        propsAt = t; aLer = true;
        new Thread(() -> {
            Map<String, String> n = new HashMap<>();
            try {
                java.lang.Process p = new ProcessBuilder("getprop").redirectErrorStream(true).start();
                try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(p.getInputStream()))) {
                    for (String l; (l = r.readLine()) != null; ) { int k = l.indexOf("]: ["); if (k > 0) n.put(l.substring(1, k), l.substring(k + 4).replaceAll("]$", "")); }
                }
                Map<String, String> o = props;
                if (o != null) for (Map.Entry<String, String> e : n.entrySet()) { String x = o.get(e.getKey()); if (!e.getValue().equals(x) && !e.getKey().contains("signalstrength")) note("propriedade " + e.getKey() + ": " + x + " → " + e.getValue()); }
                props = n;
            } catch (IOException | RuntimeException e) { note("propriedades: " + e.getMessage()); }
            aLer = false;
        }).start();
    }

    private final Runnable tick = new Runnable() {
        @Override public void run() {
            verSono();
            boolean mostrado = false; String quais = ""; int n = 0;
            for (int i = 0; i < STREAMS.length; i++) try {
                int v = am.getStreamVolume(STREAMS[i]); Integer old = vols.put(i, v);
                if (old != null && old != v) { n++; if (!mostrado) { quais = "volume " + NAMES[i] + ": " + old + " → " + v; mostrado = true; js("window.onVol&&onVol(" + v + "," + am.getStreamMaxVolume(STREAMS[i]) + ")"); } }
            } catch (Exception ignored) { }
            if (n > 0) note(quais + (n > 1 ? " (e mais " + (n - 1) + " canais)" : ""));
            int[] m = carro.mudou();
            if (m != null) { note("volume do rádio: " + m[0] + "/" + m[1]); js("window.onVol&&onVol(" + m[0] + "," + m[1] + ")"); }
            h.postDelayed(this, 200);
        }
    };

    // ---- botões da música: primeiro a app que está a tocar, depois a tecla do Android e, para parar, pede-se o som
    private boolean calado;
    private final AudioManager.OnAudioFocusChangeListener foco = f -> { if (f == AudioManager.AUDIOFOCUS_LOSS) calado = false; };
    private void tecla(int kc) { am.dispatchMediaKeyEvent(new KeyEvent(KeyEvent.ACTION_DOWN, kc)); am.dispatchMediaKeyEvent(new KeyEvent(KeyEvent.ACTION_UP, kc)); }
    private static boolean aArrancar(MediaController c) {
        android.media.session.PlaybackState p = c.getPlaybackState(); int e = p == null ? 0 : p.getState();
        return e == android.media.session.PlaybackState.STATE_PLAYING || e == android.media.session.PlaybackState.STATE_BUFFERING || e == android.media.session.PlaybackState.STATE_CONNECTING;
    }
    private MediaController musica() { MediaService m = MediaService.self; return m == null ? null : m.controller(); }
    /** Já aconteceu o que se pediu? Conta o que a app diz; o Android só decide quando nenhuma se anuncia, porque há rádios que dizem ter sempre som. */
    private boolean feito(boolean parar) { MediaController c = musica(); return c == null ? am.isMusicActive() != parar : aArrancar(c) != parar; }
    private int pedido;
    /** O play abriu a rádio: assim que ela começar a tocar, volta-se ao ecrã principal. Se a pessoa voltar antes, não se mexe em nada. */
    private long voltarAte; private boolean saiu;
    private final Runnable voltarDaRadio = new Runnable() {
        @Override public void run() {
            if (!visible) saiu = true;
            if (isDestroyed() || saiu && visible || SystemClock.elapsedRealtime() > voltarAte) return;
            MediaController c = musica();
            if (saiu && c != null && MediaService.playing(c)) { note("a rádio toca: volta ao OnHorizon"); try { startActivity(new Intent(MainActivity.this, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_REORDER_TO_FRONT)); } catch (RuntimeException ignored) { } return; }
            h.postDelayed(this, 700);
        }
    };
    @SuppressWarnings("deprecation")
    private void comando(String k) {
        MediaController c = musica();
        if (!k.equals("play")) {
            if (c == null) tecla(k.equals("next") ? KeyEvent.KEYCODE_MEDIA_NEXT : KeyEvent.KEYCODE_MEDIA_PREVIOUS);
            else if (k.equals("next")) c.getTransportControls().skipToNext(); else c.getTransportControls().skipToPrevious();
            note((k.equals("next") ? "seguinte" : "anterior") + " → " + (c == null ? "tecla" : c.getPackageName()));
            return;
        }
        int eu = ++pedido;
        if (calado) {
            calado = false; am.abandonAudioFocus(foco); note("play: som devolvido");
            // a OnAir continua a contar que toca enquanto está calada; as que pararam mesmo precisam do play
            h.postDelayed(() -> { MediaController q = musica(); if (eu == pedido && q != null && !aArrancar(q)) q.getTransportControls().play(); }, 1200);
            return;
        }
        // faz-se o que o botão mostra: a app da música manda, e o som do rádio só conta se nenhuma se anunciar
        boolean parar = c == null ? am.isMusicActive() : aArrancar(c), direto = c != null;
        int t = parar ? KeyEvent.KEYCODE_MEDIA_PAUSE : KeyEvent.KEYCODE_MEDIA_PLAY;
        if (!direto) tecla(t); else if (parar) c.getTransportControls().pause(); else c.getTransportControls().play();
        note((parar ? "pausa" : "tocar") + " → " + (direto ? c.getPackageName() : "tecla") + (am.isMusicActive() ? ", há som" : ", sem som"));
        h.postDelayed(() -> {
            if (eu != pedido || feito(parar)) return;
            if (direto) { tecla(t); note("não respondeu: tecla"); }
            // uma rádio pela internet pode levar uns segundos a arrancar
            h.postDelayed(() -> {
                if (eu != pedido || feito(parar)) return;
                if (parar) { calado = am.requestAudioFocus(foco, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN_TRANSIENT) == AudioManager.AUDIOFOCUS_REQUEST_GRANTED; note("não respondeu: pedido do som " + (calado ? "aceite" : "recusado")); }
                else if (visible) { note("ninguém respondeu: abre a rádio"); js("abrirRadio()"); voltarAte = SystemClock.elapsedRealtime() + 40000; saiu = false; h.postDelayed(voltarDaRadio, 1000); }
            }, direto ? 3000 : 500);
        }, 1500);
    }

    // ---- ecrã principal: no Android 10 ou mais recente aparece logo a pergunta; se o rádio a recusar sem a mostrar, abrem-se as definições
    private long pedidoAt;
    private void pedirPrincipal() {
        if (Build.VERSION.SDK_INT >= 29 && !Voltar.principal(this)) try {
            android.app.role.RoleManager r = getSystemService(android.app.role.RoleManager.class);
            if (r != null && r.isRoleAvailable(android.app.role.RoleManager.ROLE_HOME)) { pedidoAt = SystemClock.elapsedRealtime(); startActivityForResult(r.createRequestRoleIntent(android.app.role.RoleManager.ROLE_HOME), 8); return; }
        } catch (RuntimeException e) { note("principal: " + e.getMessage()); }
        escolherPrincipal();
    }
    private void escolherPrincipal() { open(new Intent(Settings.ACTION_HOME_SETTINGS), "Procura Ecrã principal nas definições do rádio"); }
    // depois de uma atualização, o Android por vezes esquece-se de voltar a ligar o serviço da música
    private void religarMusica() {
        String l = Settings.Secure.getString(getContentResolver(), "enabled_notification_listeners");
        if (MediaService.self == null && l != null && l.contains(getPackageName() + "/")) try { android.service.notification.NotificationListenerService.requestRebind(new ComponentName(this, MediaService.class)); } catch (RuntimeException e) { note("música: " + e.getMessage()); }
    }

    @Override protected void onResume() { super.onResume(); visible = true; verSono(); h.postDelayed(this::religarMusica, 3000); web.onResume(); full(); vols.clear(); carro.esquecer(); h.removeCallbacks(tick); h.post(tick); gps(); js("window.refresh&&refresh()");
        // voltou das definições com a autorização dada: segue sem novo toque
        if (esperaAutorizacao) { esperaAutorizacao = false; if (Build.VERSION.SDK_INT < 26 || getPackageManager().canRequestPackageInstalls()) verVersao(true); else versao("parado", null); }
        else procurar(); }
    @Override protected void onPause() { visible = false; h.removeCallbacks(tick); web.onPause(); super.onPause(); }
    @Override protected void onDestroy() { getContentResolver().unregisterContentObserver(obs); h.removeCallbacks(voltarDaRadio); h.removeCallbacks(parou); unregisterReceiver(instalador); unregisterReceiver(ecra); try { unregisterReceiver(avisos); } catch (RuntimeException ignored) { } stopGps(); stopService(new Intent(this, TripService.class)); mapa.fechar(); web.destroy(); super.onDestroy(); }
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
        if (q == 8) { if (r != RESULT_OK && SystemClock.elapsedRealtime() - pedidoAt < 1200) escolherPrincipal(); else js("window.refresh&&refresh()"); }
    }
    @Override public void onRequestPermissionsResult(int q, String[] p, int[] g) { gps(); js("window.refresh&&refresh()"); }

    // ---- versão nova: ao abrir só avisa; instalar é sempre a pedido
    private boolean aInstalar, esperaAutorizacao;
    private long vistoEm;
    private String haNova;
    private void versao(String estado, String nome) { js("window.onVersao&&onVersao(" + JSONObject.quote(estado) + "," + JSONObject.quote(nome == null ? "" : nome) + ")"); }
    private final BroadcastReceiver instalador = new BroadcastReceiver() {
        @Override public void onReceive(Context c, Intent i) {
            int r = i.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
            if (r == PackageInstaller.STATUS_PENDING_USER_ACTION) {
                Intent pedido = i.getParcelableExtra(Intent.EXTRA_INTENT);
                try { if (pedido != null) { startActivity(pedido); versao("parado", null); return; } } catch (RuntimeException e) { /* este rádio não tem o ecrã de instalar */ }
            }
            versao(r == PackageInstaller.STATUS_SUCCESS || r == PackageInstaller.STATUS_FAILURE_ABORTED ? "parado" : "recusada", null);
        }
    };
    private void procurar() {
        if (SystemClock.elapsedRealtime() - vistoEm < 60000 && vistoEm != 0) { if (haNova != null) versao("nova", haNova); return; } // a página pode ter aberto depois da resposta
        vistoEm = SystemClock.elapsedRealtime(); verVersao(false);
    }
    private void verVersao(final boolean instalar) {
        if (aInstalar) return;
        aInstalar = instalar;
        final Context c = getApplicationContext();
        if (instalar) versao("procurar", null);
        new Thread(() -> {
            String e = null, n = null;
            try {
                Versao v = Versao.nova(c);
                if (v != null) n = v.nome;
                if (instalar && v != null) { versao("descarregar", n); v.instalar(c); }
                else if (v != null) e = "nova"; else if (instalar) e = "igual";
            } catch (IOException | RuntimeException x) { note("atualizar: " + x); if (instalar) e = "falhou"; }
            final String fe = e, fn = n;
            h.post(() -> { if (instalar) aInstalar = false; else if (aInstalar) return; if (fn != null || "igual".equals(fe)) haNova = fn; if (fe != null) versao(fe, fn); });
        }).start();
    }
    private void atualizarApp() {
        if (Build.VERSION.SDK_INT < 26 || getPackageManager().canRequestPackageInstalls()) { verVersao(true); return; }
        esperaAutorizacao = true; versao("autorizar", null);
        try { startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + getPackageName()))); }
        catch (RuntimeException e) { esperaAutorizacao = false; versao("semmenu", null); }
    }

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
    // ---- aviso de velocidade, com 3 km/h de folga
    private volatile int limite; private boolean acima; private static boolean arrancou;
    private void velocidade(Location l) {
        double v = l.hasSpeed() ? l.getSpeed() * 3.6 : 0;
        boolean a = limite > 0 && v > (acima ? limite : limite + 3);
        if (a && !acima) try {
            android.media.ToneGenerator t = new android.media.ToneGenerator(AudioManager.STREAM_MUSIC, 90);
            t.startTone(android.media.ToneGenerator.TONE_PROP_BEEP2, 400); h.postDelayed(t::release, 800);
        } catch (RuntimeException e) { note("aviso: " + e.getMessage()); }
        acima = a;
    }
    private void trip(Location l) {
        double v = l.hasSpeed() ? l.getSpeed() * 3.6 : 0; if (v < 1.5) v = 0;
        double dt = lastFix == 0 ? 0 : (l.getElapsedRealtimeNanos() - lastFix) / 1e9;
        lastFix = l.getElapsedRealtimeNanos();
        if (dt > 0 && dt < 10) { secs += dt; if (v > 0) { km += v * dt / 3600; moving += dt; max = Math.max(max, v); } }
        long now = System.currentTimeMillis();
        if (v > 5) { h.removeCallbacks(parou); h.postDelayed(parou, 8000); porDizer = true; moved = now; if (now - lastSave > 15000) { lastSave = now; getPreferences(MODE_PRIVATE).edit().putLong("moved", now).apply(); } }
    }
    /** 8 s sem andar, ou o ecrã a apagar-se: diz à página onde ficou. Numa garagem sem GPS fica o último sítio conhecido, a entrada. */
    private boolean porDizer;
    private final Runnable parou = this::dizerLugar;
    private void dizerLugar() {
        h.removeCallbacks(parou); Location l = loc;
        if (!porDizer || l == null) return;
        porDizer = false;
        note("carro parado: sítio com " + Math.round(l.getAccuracy()) + " m de margem");
        js("window.onParou&&onParou(" + l.getLatitude() + "," + l.getLongitude() + "," + (l.hasAccuracy() ? l.getAccuracy() : 0) + "," + moved + ")");
    }
    @Override public void onLocationChanged(Location l) { trip(l); velocidade(l); loc = l; locAt = SystemClock.elapsedRealtime(); js("window.onGps&&onGps(" + (l.hasSpeed() ? l.getSpeed() * 3.6 : 0) + "," + (l.hasBearing() ? l.getBearing() : -1) + ")"); }
    @Override public void onStatusChanged(String p, int s, Bundle b) { }
    @Override public void onProviderEnabled(String p) { }
    @Override public void onProviderDisabled(String p) { }

    private void open(Intent i, String fail) {
        h.post(() -> { try { startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { js("say(" + JSONObject.quote(fail) + ");draw()"); } });
    }

    /** 2G a 5G. A partir do Android 11 o sistema só o diz com acesso ao telefone, que não pedimos: aí fica "Dados". */
    @SuppressWarnings("deprecation")
    private static String geracao(ConnectivityManager cm) {
        try {
            NetworkInfo i = cm.getNetworkInfo(ConnectivityManager.TYPE_MOBILE);
            int t = i == null ? 0 : i.getSubtype();
            if (t == 20) return "5G";
            if (t == 13 || t == 18 || t == 19) return "4G";
            if (t == 1 || t == 2 || t == 4 || t == 7 || t == 11 || t == 16) return "2G";
            if (t > 0) return "3G";
        } catch (RuntimeException e) { /* sem autorização */ }
        return "Dados";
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
        /** O que já vinha no rádio: as definições, o ecrã principal original e as apps de sistema (sem as do Google). [nome, componente, s|h|a] */
        @JavascriptInterface public String origem() {
            PackageManager pm = getPackageManager(); JSONArray a = new JSONArray(); Set<String> ja = new HashSet<>(); ja.add(getPackageName());
            ResolveInfo d = pm.resolveActivity(new Intent(Settings.ACTION_SETTINGS), 0);
            a.put(new JSONArray(Arrays.asList("Definições", d == null ? "" : comp(d), "s"))); if (d != null) ja.add(d.activityInfo.packageName);
            for (ResolveInfo i : pm.queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), PackageManager.MATCH_ALL))
                if (deSistema(i) && !i.activityInfo.name.endsWith("FallbackHome") && ja.add(comp(i))) a.put(new JSONArray(Arrays.asList("Ecrã original", comp(i), "h")));
            List<String[]> r = new ArrayList<>();
            for (ResolveInfo i : pm.queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0)) {
                String p = i.activityInfo.packageName;
                if (deSistema(i) && !ja.contains(p) && !ja.contains(comp(i)) && !p.startsWith("com.google.") && !p.equals("com.android.vending") && !p.equals("com.android.chrome")) r.add(new String[]{String.valueOf(i.loadLabel(pm)), comp(i), "a"});
            }
            Collator c = Collator.getInstance(); Collections.sort(r, (x, y) -> c.compare(x[0], y[0]));
            for (String[] x : r) a.put(new JSONArray(Arrays.asList(x)));
            return a.toString();
        }
        private String comp(ResolveInfo i) { return new ComponentName(i.activityInfo.packageName, i.activityInfo.name).flattenToShortString(); }
        private boolean deSistema(ResolveInfo i) { return (i.activityInfo.applicationInfo.flags & android.content.pm.ApplicationInfo.FLAG_SYSTEM) != 0; }
        /** Abre outro ecrã principal só desta vez, sem mudar o escolhido. */
        @JavascriptInterface public void casa(String comp) {
            ComponentName c = ComponentName.unflattenFromString(comp);
            if (c != null) open(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME).setComponent(c), "Não consegui abrir o ecrã original");
        }
        @JavascriptInterface public void launch(String comp) {
            ComponentName c = ComponentName.unflattenFromString(comp);
            if (c != null) open(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setComponent(c).addFlags(Intent.FLAG_ACTIVITY_RESET_TASK_IF_NEEDED), "Não consegui abrir a app");
        }
        @JavascriptInterface public String state() {
            JSONObject o = new JSONObject();
            try {
                MediaService m = MediaService.self;
                o.put("musica", !calado && am.isMusicActive());
                o.put("listener", m != null).put("notif", m == null ? 0 : m.count());
                JSONObject md = m == null ? null : m.media(); if (md != null) { if (calado) md.put("playing", false); o.put("media", md); }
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
                // força do sinal, de 0 a 4; sem valor quando não há ligação ou o rádio não a diz
                boolean wifi = false, movel = false;
                for (Network x : cm.getAllNetworks()) { NetworkCapabilities k = cm.getNetworkCapabilities(x); if (k != null) { wifi |= k.hasTransport(NetworkCapabilities.TRANSPORT_WIFI); movel |= k.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR); } }
                if (wifi) {
                    int r = ((android.net.wifi.WifiManager) getApplicationContext().getSystemService(WIFI_SERVICE)).getConnectionInfo().getRssi();
                    o.put("wifi", r > -127 && r < 0 ? android.net.wifi.WifiManager.calculateSignalLevel(r, 5) : 4);
                }
                if (Build.VERSION.SDK_INT >= 28) {
                    android.telephony.SignalStrength g = ((android.telephony.TelephonyManager) getSystemService(TELEPHONY_SERVICE)).getSignalStrength();
                    if (g != null && (movel || g.getLevel() > 0)) o.put("movel", g.getLevel());
                } else if (movel) o.put("movel", 4);
                if (movel) o.put("tipo", geracao(cm));
            } catch (Exception e) { note("estado: " + e); }
            return o.toString();
        }
        /** Segunda cópia das definições, escrita logo no disco: o navegador interno demora a gravar e pode perdê-las se a app for fechada. */
        @JavascriptInterface public void copiar(String k, String v) { if (v != null && v.length() < 20000) getSharedPreferences("copias", MODE_PRIVATE).edit().putString(k, v).commit(); }
        @JavascriptInterface public String copias() { return new JSONObject(getSharedPreferences("copias", MODE_PRIVATE).getAll()).toString(); }
        /** Volume do Android, em degraus: negativo baixa, positivo sobe, 0 só lê. Devolve "valor,máximo" e "nao" se o rádio não deixou. */
        @JavascriptInterface public String volume(int d) {
            int m = am.getStreamMaxVolume(AudioManager.STREAM_MUSIC), v = am.getStreamVolume(AudioManager.STREAM_MUSIC);
            if (d == 0) return v + "," + m;
            int n = Math.max(0, Math.min(m, v + d * Math.max(1, m / 20)));
            if (n == v) return v + "," + m;
            try { am.setStreamVolume(AudioManager.STREAM_MUSIC, n, 0); } catch (RuntimeException e) { note("volume no ecrã: " + e.getMessage()); }
            int r = am.getStreamVolume(AudioManager.STREAM_MUSIC);
            if (r == v) note("volume no ecrã: o rádio ficou em " + v);
            return r + "," + m + (r == v ? ",nao" : "");
        }
        @JavascriptInterface public void media(String k) { h.post(() -> comando(k)); }
        /** Lugar do Norteo no ecrã. l = 0 esconde-o, l < 0 fecha-o. */
        @JavascriptInterface public void mapa(int x, int y, int l, int a) {
            h.post(() -> {
                if (isDestroyed()) return;
                if (l > 0 && a > 0) { mapa.mostrar(x, y, l, a); getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); }
                else { if (l < 0) mapa.fechar(); else mapa.esconder(); getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); }
            });
        }
        /** Destino escrito no iPhone: procura na janela do Norteo ou abre a app de navegação. */
        @JavascriptInterface public void destino(String q, String pacote) {
            if ("norteo".equals(pacote)) { h.post(() -> { if (!isDestroyed()) mapa.procurar(q); }); return; }
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("geo:0,0?q=" + Uri.encode(q)));
            h.post(() -> {
                if (!pacote.isEmpty()) try { startActivity(new Intent(i).setPackage(pacote).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); return; } catch (RuntimeException e) { }
                open(i, "Não há app de navegação para abrir isto");
            });
        }
        /** O ecrã já está desenhado: a capa fica no mínimo 6 segundos, para se ver o símbolo. */
        @JavascriptInterface public void pronto() {
            h.post(() -> { if (isDestroyed()) return; web.postVisualStateCallback(1, new WebView.VisualStateCallback() {
                @Override public void onComplete(long id) { carregado = true; h.removeCallbacks(tirarCapa); if (apagadoAt == 0) h.postDelayed(tirarCapa, Math.max(500, SIMBOLO - (SystemClock.elapsedRealtime() - capaAt))); }
            }); });
        }
        @JavascriptInterface public void resetTrip() { km = secs = moving = max = 0; }
        @JavascriptInterface public String versao() { return Versao.minha(MainActivity.this).versionName; }
        @JavascriptInterface public void procurar() { h.post(() -> MainActivity.this.procurar()); }
        @JavascriptInterface public void atualizar() { h.post(() -> atualizarApp()); }
        /** Limite do aviso de velocidade, em km/h; 0 desliga. */
        @JavascriptInterface public void limite(int v) { limite = v; }
        /** Verdade só na primeira vez que se pergunta depois de o rádio arrancar. */
        @JavascriptInterface public boolean arranque() {
            int n = Settings.Global.getInt(getContentResolver(), Settings.Global.BOOT_COUNT, 0);
            android.content.SharedPreferences p = getPreferences(MODE_PRIVATE);
            if (n == 0) { boolean r = !arrancou && SystemClock.elapsedRealtime() < 180000; arrancou = true; return r; }
            if (p.getInt("arranque", 0) == n) return false;
            p.edit().putInt("arranque", n).apply(); return true;
        }
        /** Ecrã apagado: baixa o brilho ao mínimo só enquanto o OnHorizon está à frente. */
        @JavascriptInterface public void apagar(boolean sim) {
            h.post(() -> { android.view.WindowManager.LayoutParams a = getWindow().getAttributes(); a.screenBrightness = sim ? 0.01f : -1f; getWindow().setAttributes(a); });
        }
        @JavascriptInterface public void sys(String k) {
            Uri me = Uri.parse("package:" + getPackageName());
            switch (k) {
                case "home": h.post(MainActivity.this::pedirPrincipal); break;
                case "listener":
                    if (Build.VERSION.SDK_INT >= 30) {
                        // vai direto ao interruptor do OnHorizon; se o rádio não tiver esse ecrã, abre a lista
                        Intent li = new Intent(Settings.ACTION_NOTIFICATION_LISTENER_DETAIL_SETTINGS).putExtra(Settings.EXTRA_NOTIFICATION_LISTENER_COMPONENT_NAME, new ComponentName(MainActivity.this, MediaService.class).flattenToString()).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                        h.post(() -> { try { startActivity(li); } catch (RuntimeException e) { open(new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS), "Este rádio não tem esse menu"); } });
                    } else open(new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS), "Este rádio não tem esse menu");
                    break;
                case "overlay": open(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, me), "Este rádio não tem esse menu"); break;
                case "gps": open(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, me), "Este rádio não tem esse menu"); break;
                case "voice": open(new Intent(Intent.ACTION_VOICE_COMMAND), "Não há assistente de voz neste rádio"); break;
                case "wifi": open(new Intent(Settings.ACTION_WIFI_SETTINGS), "Este rádio não tem esse menu"); break;
                case "bluetooth": open(new Intent(Settings.ACTION_BLUETOOTH_SETTINGS), "Este rádio não tem esse menu"); break;
                case "sound": open(new Intent(Settings.ACTION_SOUND_SETTINGS), "Este rádio não tem esse menu"); break;
                case "display": open(new Intent(Settings.ACTION_DISPLAY_SETTINGS), "Este rádio não tem esse menu"); break;
                case "date": open(new Intent(Settings.ACTION_DATE_SETTINGS), "Este rádio não tem esse menu"); break;
                case "apps": open(new Intent(Settings.ACTION_APPLICATION_SETTINGS), "Este rádio não tem esse menu"); break;
                default: if (k.startsWith("app:")) { ComponentName c = ComponentName.unflattenFromString(k.substring(4)); if (c != null) open(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + c.getPackageName())), "Este rádio não tem esse menu"); } break;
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
            for (int i = 0; i < 6; i++) try { s.append(NAMES[i]).append(' ').append(am.getStreamVolume(STREAMS[i])).append('/').append(am.getStreamMaxVolume(STREAMS[i])).append("  "); } catch (Exception ignored) { }
            a.put(s.toString().trim());
            a.put("Volume fixo: " + (am.isVolumeFixed() ? "sim" : "não") + " · sobre outras apps: " + (Settings.canDrawOverlays(MainActivity.this) ? "sim" : "não") + " · versão " + Versao.minha(MainActivity.this).versionName);
            a.put("Volume do rádio:" + VolumeCarro.resumo() + " · avisos encontrados: " + (nAvisos < 0 ? "à procura" : "" + nAvisos));
            MediaService ms = MediaService.self;
            a.put("Som: " + (am.isMusicActive() ? "ativo" : "parado") + " · " + (ms == null ? "sem autorização da música" : ms.sessoes()));
            StringBuilder q = new StringBuilder("Apps do rádio:");
            try {
                java.util.TreeSet<String> t = new java.util.TreeSet<>();
                for (ResolveInfo r : getPackageManager().queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0))
                    if ((r.activityInfo.applicationInfo.flags & android.content.pm.ApplicationInfo.FLAG_SYSTEM) != 0 && !r.activityInfo.packageName.matches("com\\.(google|android)\\..*")) t.add(r.activityInfo.packageName);
                for (String x : t) q.append(' ').append(x);
            } catch (RuntimeException e) { q.append(" ?"); }
            for (int i = 0; i < q.length() && i < 240; i += 120) a.put(q.substring(i, Math.min(q.length(), i + 120)));
            lerProps();
            if (log.isEmpty()) a.put("Ainda sem sinais. Mexe no volume.");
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
