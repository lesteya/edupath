import React, { useState } from "react";

interface Props {
  starterCode: string;
  language: string;
  onRun: (code: string) => Promise<{ status: string; passed_cases: number; total_cases: number }>;
}
