const OPTIONS = [
  { value: 1, label: "Strongly\nDisagree", short: "1", color: "hover:bg-red-900/40 hover:border-red-600 hover:text-red-300" },
  { value: 2, label: "Disagree", short: "2", color: "hover:bg-orange-900/40 hover:border-orange-600 hover:text-orange-300" },
  { value: 3, label: "Neutral", short: "3", color: "hover:bg-gray-700 hover:border-gray-500 hover:text-gray-200" },
  { value: 4, label: "Agree", short: "4", color: "hover:bg-blue-900/40 hover:border-blue-600 hover:text-blue-300" },
  { value: 5, label: "Strongly\nAgree", short: "5", color: "hover:bg-green-900/40 hover:border-green-600 hover:text-green-300" },
];

export default function InputBar({ onAnswer }) {
  return (
    <div className="flex flex-col gap-2 mt-2">
      <p className="text-xs text-gray-500 px-1">How much do you agree with this statement?</p>
      <div className="flex gap-2">
        {OPTIONS.map((opt) => (
          <button
            key={opt.value}
            onClick={() => onAnswer(opt.value)}
            className={`flex-1 flex flex-col items-center justify-center gap-1 py-3 px-1 rounded-xl border border-gray-700 bg-gray-900 text-gray-400 text-xs transition-all duration-150 active:scale-95 cursor-pointer ${opt.color}`}
          >
            <span className="text-base font-semibold">{opt.short}</span>
            <span className="leading-tight text-center whitespace-pre-line text-[10px]">{opt.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
