import React, { useState } from "react";

interface Props {
  starterCode: string;
  language: string;
  onRun: (code: string) => Promise<{ status: string; passed_cases: number; total_cases: number }>;
}

export const LabRunner: React.FC<Props> = ({ starterCode, language, onRun }) => {
  const [code, setCode] = useState(starterCode);
  const [running, setRunning] = useState(false);
  const [outcome, setOutcome] = useState<{ status: string; passed_cases: number; total_cases: number } | null>(null);

  const handleExecute = async () => {
    setRunning(true);
    try {
      const res = await onRun(code);
      setOutcome(res);
    } finally {
      setRunning(false);
    }
  };

  return (
    <section className="lab-runner">
      <header className="lab-runner__header">
        <h3>Coding Lab ({language})</h3>
        <button type="button" className="btn btn--primary" onClick={handleExecute} disabled={running}>
          {running ? "Running tests..." : "Run test cases"}
        </button>
      </header>
      <textarea
        className="code-editor"
        rows={14}
        value={code}
        onChange={(e) => setCode(e.target.value)}
        spellCheck={false}
      />
      {outcome && (
        <div className={`lab-outcome lab-outcome--${outcome.status}`}>
          Status: <strong>{outcome.status}</strong> ({outcome.passed_cases}/{outcome.total_cases} passed)
        </div>
      )}
    </section>
  );
};
