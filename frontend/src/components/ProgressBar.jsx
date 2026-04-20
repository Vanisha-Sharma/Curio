export default function ProgressBar({ done, total, percentage }) {
  return (
    <div className="px-6 py-3 border-b border-gray-800 bg-gray-900/50">
      <div className="flex justify-between text-xs text-gray-500 mb-1.5">
        <span>Question {Math.min(done + 1, total)} of {total}</span>
        <span className="text-indigo-400 font-medium">{percentage}% complete</span>
      </div>
      <div className="h-1.5 bg-gray-800 rounded-full overflow-hidden">
        <div
          className="h-full bg-indigo-500 rounded-full transition-all duration-500 ease-out"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  );
}
