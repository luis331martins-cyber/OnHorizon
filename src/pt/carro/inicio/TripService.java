package pt.carro.inicio;

import android.app.*;
import android.content.Intent;
import android.os.Build;
import android.os.IBinder;

/** Mantém o GPS ativo com outra app à frente, para a viagem e o estacionamento ficarem certos. Também vigia o volume. */
public class TripService extends Service {
    private VolumeWatcher volume;
    private static volatile TripService eu;
    /** Volume que não veio dos canais do Android, com outra app à frente. Chamado no fio principal. */
    static void volume(int v, int max) { TripService t = eu; if (t != null && t.volume != null) t.volume.show(v, max); }
    @Override public void onDestroy() { eu = null; if (volume != null) volume.stop(); super.onDestroy(); }
    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int id) {
        Notification.Builder b;
        if (Build.VERSION.SDK_INT >= 26) {
            getSystemService(NotificationManager.class).createNotificationChannel(new NotificationChannel("viagem", "Viagem", NotificationManager.IMPORTANCE_MIN));
            b = new Notification.Builder(this, "viagem");
        } else b = new Notification.Builder(this).setPriority(Notification.PRIORITY_MIN);
        startForeground(1, b.setSmallIcon(R.drawable.ic_nota).setContentTitle("OnHorizon").setContentText("A registar a viagem").build());
        if (volume == null) { volume = new VolumeWatcher(getApplicationContext()); volume.start(); }
        eu = this;
        return START_NOT_STICKY;
    }
}
