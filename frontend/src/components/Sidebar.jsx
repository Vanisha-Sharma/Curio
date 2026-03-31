import { useState, useCallback } from "react";

const LANGUAGES = ["English", "Hindi", "Marathi", "Gujarati", "Japanese", "Korean"];

const RIASEC_LABELS = {
  R: "Realistic",
  I: "Investigative",
  A: "Artistic",
  S: "Social",
  E: "Enterprising",
  C: "Conventional",
};

const RIASEC_COLORS = {
  R: "bg-orange-500",
  I: "bg-blue-500",
  A: "bg-purple-500",
  S: "bg-green-500",
  E: "bg-yellow-500",
  C: "bg-teal-500",
};

export default function Sidebar({ language, setLanguage, onStart, onReset, started, finished, result }) {
  return (
    <aside className="w-64 bg-gray-900 border-r border-gray-800 flex flex-col h-screen overflow-y-auto scrollbar-thin scrollbar-thumb-gray-700 scrollbar-track-gray-900">
      {/* Logo */}
      <div className="px-5 py-5 border-b border-gray-800">
        <div className="flex items-center gap-2 mb-1">
          <span className="text-2xl font-bold text-white tracking-tight">Curio</span>
          <span className="text-xs bg-indigo-600 text-white px-2 py-0.5 rounded-full font-medium">v1.0</span>
        </div>
        <p className="text-xs text-gray-400 leading-relaxed">
          AI career guidance for Indian students
        </p>
      </div>

      {/* Language selector */}
      <div className="px-5 py-4 border-b border-gray-800">
        <p className="text-xs text-gray-500 uppercase tracking-widest mb-2 font-medium">Language</p>
        <div className="flex flex-col gap-1.5">
          {LANGUAGES.map((lang) => (
            <button
              key={lang}
              onClick={() => setLanguage(lang)}
              disabled={started && !finished}
              className={`text-sm text-left px-3 py-2 rounded-lg transition-all duration-150 ${
                language === lang
                  ? "bg-indigo-600 text-white font-medium"
                  : "text-gray-400 hover:bg-gray-800 hover:text-white"
              } disabled:opacity-40 disabled:cursor-not-allowed`}
            >
              {lang === "English" && "🇬🇧 English (English)"}
              {lang === "Hindi" && "🇮🇳 हिंदी (Hindi)"}
              {lang === "Marathi" && "🇮🇳 मराठी (Marathi)"}
              {lang === "Gujarati" && "🇮🇳 ગુજરાતી (Gujarati)"}
              {lang === "Japanese" && "🇯🇵 日本語 (Japanese)"}
              {lang === "Korean" && "🇰🇷 한국어 (Korean)"}
            </button>
          ))}
        </div>
      </div>

      {/* About */}
      <div className="px-5 py-4 border-b border-gray-800">
        <p className="text-xs text-gray-500 uppercase tracking-widest mb-2 font-medium">About</p>
        <p className="text-xs text-gray-400 leading-relaxed">
          Based on Holland's <span className="text-indigo-400 font-medium">RIASEC</span> framework.
          18 questions · 6 languages · personalised stream & career recommendations.
        </p>
      </div>

      {/* RIASEC scores */}
      {finished && result && (
        <div className="px-5 py-4 border-b border-gray-800">
          <p className="text-xs text-gray-500 uppercase tracking-widest mb-3 font-medium">Your RIASEC Profile</p>
          <div className="flex flex-col gap-2">
            {Object.entries(result.score_percentages)
              .sort(([, a], [, b]) => b - a)
              .map(([type, pct]) => (
                <div key={type}>
                  <div className="flex justify-between text-xs mb-1">
                    <span className="text-gray-300">{RIASEC_LABELS[type]}</span>
                    <span className="text-gray-500">{pct}%</span>
                  </div>
                  <div className="h-1.5 bg-gray-800 rounded-full overflow-hidden">
                    <div
                      className={`h-full rounded-full ${RIASEC_COLORS[type]} transition-all duration-700`}
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                </div>
              ))}
          </div>
        </div>
      )}

      {/* Spacer */}
      <div className="flex-1" />

      {/* Actions */}
      <div className="px-5 py-4 border-t border-gray-800 flex flex-col gap-2">
        {!started ? (
          <button
            onClick={onStart}
            className="w-full bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-medium py-2.5 rounded-lg transition-all duration-150 active:scale-95"
          >
            Start Assessment
          </button>
        ) : (
          <button
            onClick={onReset}
            className="w-full bg-gray-800 hover:bg-gray-700 text-gray-300 text-sm font-medium py-2.5 rounded-lg transition-all duration-150 active:scale-95"
          >
            ↺ Start Over
          </button>
        )}
        <p className="text-xs text-gray-600 text-center">Built by Vanisha Sharma · GIT Jaipur</p>
      </div>
    </aside>
  );
}