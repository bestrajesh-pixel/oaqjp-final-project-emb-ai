"use strict";

document.getElementById("analyzeButton").addEventListener("click", async () => {
  const statement = document.getElementById("textToAnalyze").value;
  const statementElement = document.getElementById("statement");
  const resultElement = document.getElementById("result");

  statementElement.textContent = `Statement: ${statement}`;
  resultElement.textContent = "Analyzing…";

  try {
    const query = new URLSearchParams({ textToAnalyze: statement });
    const response = await fetch(`/emotionDetector?${query}`);
    const result = await response.text();
    resultElement.textContent = result;
  } catch (error) {
    resultElement.textContent = "Unable to reach the emotion detection service.";
  }
});
