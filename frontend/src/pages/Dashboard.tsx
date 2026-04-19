import { useState } from 'react';
import UploadDropzone from '../components/UploadDropzone';
import ResultCard from '../components/ResultCard';
import { useJobStatus } from '../hooks/useJobStatus';
import { ShieldAlert } from 'lucide-react';

export default function Dashboard() {
  const [jobId, setJobId] = useState<number | null>(null);
  const job = useJobStatus(jobId);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans">
      <header className="bg-white border-b border-slate-200 px-8 py-4 flex items-center justify-between sticky top-0 z-10 shadow-sm">
        <div className="flex items-center gap-2">
          <ShieldAlert className="text-indigo-600 w-8 h-8" />
          <h1 className="text-2xl font-bold tracking-tight text-slate-800">AuthentiMedia</h1>
        </div>
        <div className="text-sm font-medium text-slate-500 bg-slate-100 px-3 py-1 rounded-full cursor-default">
          Workspace: demo_user
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-6 py-12">
        <div className="text-center mb-10">
          <h2 className="text-4xl font-extrabold tracking-tight text-slate-900 sm:text-5xl">
            Detect Deepfakes <span className="text-indigo-600">Instantly</span>
          </h2>
          <p className="mt-4 text-lg text-slate-500 max-w-2xl mx-auto">
            Upload any video or audio file. Our multimodal AI analyzes both visual anomalies and synthetic voice patterns to detect state-of-the-art deepfakes.
          </p>
        </div>

        <div className="bg-white p-8 rounded-2xl shadow-sm border border-slate-200 mb-8">
          <UploadDropzone onJob={setJobId} />
        </div>

        {jobId && (
          <div className="mt-8 transition-all duration-500 ease-in-out">
            <ResultCard job={job} />
          </div>
        )}
      </main>
    </div>
  );
}
