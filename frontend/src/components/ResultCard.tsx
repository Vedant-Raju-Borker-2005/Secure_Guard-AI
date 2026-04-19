import { CheckCircle, AlertTriangle, XCircle } from 'lucide-react';

export default function ResultCard({ job }: { job: any }) {
  if (!job) return null;
  
  const isPending = job.status === 'PENDING' || job.status === 'PROCESSING';
  
  if (isPending) {
    return (
       <div className="p-8 rounded-2xl shadow-sm border border-slate-200 bg-white text-center">
         <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary mx-auto mb-4"></div>
         <h3 className="text-xl font-semibold text-slate-700 animate-pulse">Analyzing Video...</h3>
         <p className="text-slate-500 mt-2">Running through multi-modal detection models.</p>
       </div>
    );
  }

  // Final Results
  const isFake = job.verdict === 'FAKE';
  const isAuth = job.verdict === 'AUTHENTIC';
  
  const colorClass = isFake ? 'text-red-600' : isAuth ? 'text-emerald-600' : 'text-amber-500';
  const bgClass = isFake ? 'bg-red-50 border-red-100' : isAuth ? 'bg-emerald-50 border-emerald-100' : 'bg-amber-50 border-amber-100';

  return (
    <div className={`p-8 rounded-2xl shadow-sm border bg-white`}>
      <div className={`mb-6 p-6 rounded-xl border ${bgClass} flex items-center justify-between`}>
        <div>
          <h2 className="text-sm font-semibold uppercase tracking-wider text-slate-500">Verdict</h2>
          <div className={`text-4xl font-black mt-1 flex items-center gap-3 ${colorClass}`}>
            {isFake && <XCircle size={36} />}
            {isAuth && <CheckCircle size={36} />}
            {!isFake && !isAuth && <AlertTriangle size={36} />}
            {job.verdict}
          </div>
        </div>
        <div className="text-right">
          <h2 className="text-sm font-semibold uppercase tracking-wider text-slate-500">Confidence</h2>
          <div className="text-4xl font-black mt-1 text-slate-800">
            {job.final_score ? (job.final_score * 100).toFixed(1) : 0}%
          </div>
        </div>
      </div>
      
      <div className="grid grid-cols-2 gap-4 mt-6">
        <div className="p-4 rounded-lg bg-slate-50 border border-slate-100">
          <p className="text-sm text-slate-500 font-medium">Video Analysis</p>
          <p className="text-2xl font-bold mt-1">{(job.video_score * 100).toFixed(1)}%</p>
        </div>
        <div className="p-4 rounded-lg bg-slate-50 border border-slate-100">
          <p className="text-sm text-slate-500 font-medium">Audio Analysis</p>
          <p className="text-2xl font-bold mt-1">{(job.audio_score * 100).toFixed(1)}%</p>
        </div>
      </div>
{/* 
      <div className="grid grid-cols-2 gap-6 mt-6">
        {job.heatmap_url && (
            <div>
              <h3 className="text-sm font-semibold mb-2">Video Grad-CAM</h3>
              <img src={job.heatmap_url} className="rounded-lg border shadow-sm w-full" alt="Heatmap" />
            </div>
        )}
        {job.spectrogram_url && (
            <div>
              <h3 className="text-sm font-semibold mb-2">Audio Spectrogram</h3>
              <img src={job.spectrogram_url} className="rounded-lg border shadow-sm w-full" alt="Spectrogram" />
            </div>
        )}
      </div> 
*/}
    </div>
  );
}
