"use client";
import Link from 'next/link';

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gray-900 text-white">
      <h1 className="text-4xl font-bold mb-8">AI Studio V2</h1>
      <div className="grid grid-cols-3 gap-4">
        <Link href="/genai" className="bg-blue-600 px-6 py-3 rounded text-center hover:bg-blue-700">GenAI Chat</Link>
        <Link href="/autonlp" className="bg-purple-600 px-6 py-3 rounded text-center hover:bg-purple-700">AutoNLP Training</Link>
        <Link href="/autodl" className="bg-indigo-600 px-6 py-3 rounded text-center hover:bg-indigo-700">AutoDL (GPU)</Link>
      </div>
    </div>
  );
}