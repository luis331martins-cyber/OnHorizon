package pt.carro.inicio;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;

/**
 * Volta a abrir o OnHorizon depois de uma atualização e, se ainda não for o ecrã principal, quando o rádio liga.
 * A partir do Android 10 só resulta com a autorização "Volume sobre outras apps".
 */
public class Voltar extends BroadcastReceiver {
    static boolean principal(Context c) {
        ResolveInfo r = c.getPackageManager().resolveActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), PackageManager.MATCH_DEFAULT_ONLY);
        return r != null && c.getPackageName().equals(r.activityInfo.packageName);
    }
    @Override public void onReceive(Context c, Intent i) {
        String a = i.getAction();
        if (!Intent.ACTION_MY_PACKAGE_REPLACED.equals(a) && !(Intent.ACTION_BOOT_COMPLETED.equals(a) && !principal(c))) return;
        try { c.startActivity(new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (RuntimeException e) { /* este rádio não deixa: abre-se à mão */ }
    }
}
