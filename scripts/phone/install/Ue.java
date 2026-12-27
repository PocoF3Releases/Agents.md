import android.os.*;
public class Ue {
  static int last=-1;
  public static void main(String[] a) throws Exception {
    Looper.prepareMainLooper();
    UpdateEngine u=new UpdateEngine();
    u.bind(new UpdateEngineCallback(){
      public void onStatusUpdate(int s,float p){ int q=s*1000+(int)(p*20); if(q!=last){last=q; System.out.println("status "+s+" "+(int)(p*100)+"%"); System.out.flush();} if(a.length==0) System.exit(0);}
      public void onPayloadApplicationComplete(int e){ System.out.println("complete error="+e); System.out.flush(); System.exit(0);}
    }, new Handler(Looper.getMainLooper()));
    if(a.length>0){ String[] h=new String[a.length-3]; System.arraycopy(a,3,h,0,h.length); u.applyPayload(a[0],Long.parseLong(a[1]),Long.parseLong(a[2]),h);}
    Looper.loop();
  }
}
