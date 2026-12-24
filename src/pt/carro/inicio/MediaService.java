package pt.carro.inicio;

import android.content.ComponentName;
import android.graphics.Bitmap;
import android.media.MediaMetadata;
import android.media.session.MediaController;
import android.media.session.MediaSessionManager;
import android.media.session.PlaybackState;
import android.os.SystemClock;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import java.io.ByteArrayOutputStream;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import org.json.JSONObject;

/** Música a tocar e contagem de notificações. */
public class MediaService extends NotificationListenerService {
    static volatile MediaService self;

    @Override public void onListenerConnected() {
        self = this;
    }
    @Override public void onListenerDisconnected() { stop(); }
    @Override public void onDestroy() { stop(); super.onDestroy(); }
    private void stop() { if (self == this) self = null; }

    MediaController controller() {
        try {
            MediaSessionManager m = (MediaSessionManager) getSystemService(MEDIA_SESSION_SERVICE);
            List<MediaController> l = m.getActiveSessions(new ComponentName(this, MediaService.class));
            for (MediaController c : l) if (playing(c)) return c;
            return l.isEmpty() ? null : l.get(0);
        } catch (Exception e) { return null; }
    }
    /** Para o Diagnóstico: apps com som e o estado de cada uma. */
    String sessoes() {
        try {
            StringBuilder s = new StringBuilder();
            for (MediaController c : ((MediaSessionManager) getSystemService(MEDIA_SESSION_SERVICE)).getActiveSessions(new ComponentName(this, MediaService.class))) {
                PlaybackState p = c.getPlaybackState(); s.append(' ').append(c.getPackageName()).append(playing(c) ? " a tocar" : " estado " + (p == null ? "?" : p.getState())).append(';');
            }
            return s.length() == 0 ? "nenhuma app se anuncia" : s.toString().trim();
        } catch (Exception e) { return "erro " + e.getMessage(); }
    }
    static boolean playing(MediaController c) {
        PlaybackState p = c.getPlaybackState();
        return p != null && p.getState() == PlaybackState.STATE_PLAYING;
    }
    int count() {
        try {
            Set<String> s = new HashSet<>();
            for (StatusBarNotification n : getActiveNotifications())
                if (n.isClearable() && !n.getPackageName().equals(getPackageName())) s.add(n.getKey());
            return s.size();
        } catch (Exception e) { return 0; }
    }
    JSONObject media() throws Exception {
        MediaController c = controller();
        if (c == null) return null;
        JSONObject o = new JSONObject();
        MediaMetadata m = c.getMetadata();
        String t = null, a = null; long d = 0;
        if (m != null) {
            t = m.getString(MediaMetadata.METADATA_KEY_TITLE);
            if (t == null) t = m.getString(MediaMetadata.METADATA_KEY_DISPLAY_TITLE);
            a = m.getString(MediaMetadata.METADATA_KEY_ARTIST);
            if (a == null) a = m.getString(MediaMetadata.METADATA_KEY_DISPLAY_SUBTITLE);
            d = m.getLong(MediaMetadata.METADATA_KEY_DURATION);
        }
        PlaybackState p = c.getPlaybackState();
        long pos = 0;
        if (p != null) {
            pos = p.getPosition();
            if (playing(c)) pos += (long) ((SystemClock.elapsedRealtime() - p.getLastPositionUpdateTime()) * p.getPlaybackSpeed());
        }
        o.put("title", t == null ? "" : t).put("artist", a == null ? "" : a).put("pkg", c.getPackageName());
        o.put("playing", playing(c)).put("p", d > 0 ? Math.max(0, Math.min(1, pos / (double) d)) : 0);
        o.put("art", art(m) != null);
        return o;
    }
    private static Bitmap art(MediaMetadata m) {
        if (m == null) return null;
        Bitmap b = m.getBitmap(MediaMetadata.METADATA_KEY_ALBUM_ART);
        if (b == null) b = m.getBitmap(MediaMetadata.METADATA_KEY_ART);
        return b == null ? m.getBitmap(MediaMetadata.METADATA_KEY_DISPLAY_ICON) : b;
    }
    byte[] artBytes() {
        MediaController c = controller();
        Bitmap b = c == null ? null : art(c.getMetadata());
        if (b == null) return null;
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        b.compress(Bitmap.CompressFormat.JPEG, 88, o);
        return o.toByteArray();
    }
}
