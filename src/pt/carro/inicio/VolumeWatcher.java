package pt.carro.inicio;

import android.content.Context;
import android.graphics.Color;
import android.graphics.PixelFormat;
import android.graphics.drawable.ClipDrawable;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.LayerDrawable;
import android.media.AudioManager;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.view.Gravity;
import android.view.WindowManager;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

/** Mostra o volume por cima das outras apps quando o launcher não está à vista. */
class VolumeWatcher implements Runnable {
    private final Context c;
    private final Handler h = new Handler(Looper.getMainLooper());
    private final AudioManager am;
    private int last = -1;
    private final VolumeCarro carro = new VolumeCarro();
    private LinearLayout box; private TextView num; private ProgressBar bar;
    private final Runnable hide = this::remove;

    VolumeWatcher(Context c) { this.c = c; am = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE); }
    void start() { h.post(this); }
    void stop() { h.removeCallbacks(this); h.removeCallbacks(hide); remove(); }

    @Override public void run() {
        try {
            int v = am.getStreamVolume(AudioManager.STREAM_MUSIC);
            if (last >= 0 && v != last && !MainActivity.visible) show(v, am.getStreamMaxVolume(AudioManager.STREAM_MUSIC));
            last = v;
            int[] m = carro.mudou();
            if (m != null && !MainActivity.visible) show(m[0], m[1]);
        } catch (Exception ignored) { }
        h.postDelayed(this, 250);
    }
    private int dp(float v) { return Math.round(v * c.getResources().getDisplayMetrics().density); }
    private static GradientDrawable round(int color, float r) { GradientDrawable g = new GradientDrawable(); g.setColor(color); g.setCornerRadius(r); return g; }

    void show(int v, int max) {
        if (!Settings.canDrawOverlays(c)) return;
        if (box == null) {
            box = new LinearLayout(c); box.setGravity(Gravity.CENTER_VERTICAL);
            box.setPadding(dp(24), 0, dp(24), 0); box.setBackground(round(0xF014161C, dp(30)));
            TextView t = new TextView(c); t.setText("Volume"); t.setTextColor(Color.WHITE); t.setTextSize(18);
            bar = new ProgressBar(c, null, android.R.attr.progressBarStyleHorizontal);
            LayerDrawable ld = new LayerDrawable(new android.graphics.drawable.Drawable[]{ round(0x40FFFFFF, dp(4)), new ClipDrawable(round(0xFFE0202B, dp(4)), Gravity.START, ClipDrawable.HORIZONTAL) });
            ld.setId(0, android.R.id.background); ld.setId(1, android.R.id.progress); bar.setProgressDrawable(ld);
            num = new TextView(c); num.setTextColor(Color.WHITE); num.setTextSize(24); num.setGravity(Gravity.END);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(8), 1); lp.setMargins(dp(18), 0, dp(10), 0);
            box.addView(t); box.addView(bar, lp); box.addView(num, new LinearLayout.LayoutParams(dp(44), -2));
            WindowManager.LayoutParams p = new WindowManager.LayoutParams(dp(380), dp(60),
                Build.VERSION.SDK_INT >= 26 ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY : WindowManager.LayoutParams.TYPE_PHONE,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN, PixelFormat.TRANSLUCENT);
            p.gravity = Gravity.TOP | Gravity.CENTER_HORIZONTAL; p.y = dp(16);
            try { ((WindowManager) c.getSystemService(Context.WINDOW_SERVICE)).addView(box, p); } catch (Exception e) { box = null; return; }
        }
        bar.setMax(max); bar.setProgress(v); num.setText(String.valueOf(v));
        h.removeCallbacks(hide); h.postDelayed(hide, 2000);
    }
    private void remove() {
        if (box != null) try { ((WindowManager) c.getSystemService(Context.WINDOW_SERVICE)).removeView(box); } catch (Exception ignored) { }
        box = null;
    }
}
