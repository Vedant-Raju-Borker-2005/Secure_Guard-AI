import { useDropzone } from 'react-dropzone';
import axios from 'axios';
import { useState } from 'react';
import { api } from '../api/client';
import { UploadCloud } from 'lucide-react';

export default function UploadDropzone({ onJob }: { onJob: (id: number) => void }) {
  const [progress, setProgress] = useState(0);
  const [loading, setLoading] = useState(false);

  const onDrop = async (files: File[]) => {
    const file = files[0];
    if (!file) return;

    setLoading(true);
    setProgress(0);
    
    try {
      // 1. Get presigned URL
      const { data } = await api.post('/upload/presign', null, { 
        params: { filename: file.name, content_type: file.type }
      });

      // 2. Upload directly to S3 (or mock endpoint)
      await axios.put(data.upload_url, file, {
        headers: { 'Content-Type': file.type },
        onUploadProgress: (e) => setProgress(Math.round((e.loaded * 100) / (e.total ?? 1)))
      });

      // 3. Create job in backend
      const job = await api.post('/jobs', { s3_key: data.s3_key });
      onJob(job.data.id);
    } catch (e) {
      console.error(e);
      alert("Error uploading file.");
    } finally {
      setLoading(false);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop, 
    accept: { 'video/*': [], 'audio/*': [] }, 
    maxSize: 500 * 1024 * 1024
  });

  return (
    <div 
      {...getRootProps()} 
      className={`border-2 border-dashed rounded-xl p-10 text-center cursor-pointer transition-colors duration-200 ${
        isDragActive ? 'border-primary bg-primary/5' : 'border-slate-300 hover:border-primary'
      }`}
    >
      <input {...getInputProps()} />
      <UploadCloud className="w-16 h-16 mx-auto mb-4 text-slate-400" />
      {isDragActive ? 
        <p className="text-xl font-medium text-slate-700">Drop video here...</p> : 
        <p className="text-xl font-medium text-slate-700">Drag & drop a media file, or click to select</p>
      }
      <p className="text-slate-500 mt-2 text-sm">Supports MP4, MOV, WAV, MP3 up to 500MB</p>
      
      {loading && progress > 0 && (
        <div className="w-full mt-6">
          <div className="flex justify-between text-sm mb-1 text-slate-600">
            <span>Uploading...</span>
            <span>{progress}%</span>
          </div>
          <progress value={progress} max={100} className="w-full h-2 rounded overflow-hidden" />
        </div>
      )}
    </div>
  );
}
