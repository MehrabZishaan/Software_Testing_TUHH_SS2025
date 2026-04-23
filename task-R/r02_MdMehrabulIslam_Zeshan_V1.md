# Research Task 02: Comprehensive Analysis

## Instructions
- Answer ALL questions from ALL expert groups (9 questions total)
- Answer each question in 2-3 sentences only
- Be concise and focus on key information
- Include relevant technical details where appropriate

---

## Expert Group 1 (Sections 3.2 & 4.3)

### Question 1: Explain the prompt engineering process used in the study.
*Programmatic Extraction. Prompt Template. Batch Prompting. Test Extraction & Cleaning.
Prompt quality and structure directly affect test quality. Simple prompts work well for trivial methods, but not for complex logic or context-dependent methods.*

### Question 2: Analyze and interpret Figure 9 in the paper.
*For simple classes (few methods):ChatGPT performs well — high prompt success rate (near 100%).
For complex classes (many methods):Success rate drops sharply, often below 50%.This trend reflects difficulty in understanding, reasoning, or generating tests for complex APIs.*

### Question 3: Discuss the issues with complex classes and the limitations of prediction-based approaches.
*Issues: State Management. Inter-method Dependencies. Constructor/Context Misuse.
Limitations: No Real Program Execution. Surface-Level Reasoning. No Coverage Feedback Loop*

---

## Expert Group 2 (Section 4.1)

### Question 1: Explain the technical terms "cognitive complexity" and "cyclomatic complexity".
*Cognitive Complexity: Measures how difficult code is to understand from a human perspective. It accounts for control flow, nesting, and the effort to mentally track the logic. A higher value means the code is more mentally demanding for a developer to comprehend.
Cyclomatic Complexity: A metric that measures the number of linearly independent paths through a method or program. Helps assess the minimum number of test cases needed for full branch coverage. Higher complexity indicates more branching and potentially more test effort required.*

### Question 2: Analyze and interpret Tables 6 and 7.
*Table 6: ChatGPT-generated tests are significantly more complex both cognitively and cyclomatically. They also have 3× more style violations on average. This suggests ChatGPT produces tests that are harder to read, understand, and maintain.
Table 7: ChatGPT tests are much less maintainable, as shown by a low maintainability index.The Halstead volume is also much higher, indicating more complex and verbose code. Overall, EvoSuite produces more concise, maintainable, and stylistically consistent test code.*

### Question 3: Explain what constitutes a code style violation in the context of the study.
*Style violations were used as a proxy for readability and code hygiene. More violations = lower quality, more work for developers to clean up.*

---

## Expert Group 3 (Section 4.2)

### Question 1: Identify which steps in the testing process need to be done manually.
*Understanding Requirements or Specifications. Writing Prompts & Verifying Test Intent. Validating the Generated Tests. Setting Up Test Execution & Compilation. *

### Question 2: Discuss scenarios where ChatGPT is likely to be not usable for test generation.
*Lack of Clear API or Method Documentation. Complex Business Logic or State-Dependent Code. Third-party or External Dependencies. Highly Domain-Specific Code. Security-Critical or Regulated Systems. *

### Question 3: Analyze when ChatGPT-generated tests are likely to be incorrect.
*Incorrect or Missing Assertions. Unrealistic Input Values. Misunderstanding Method Purpose. Static vs. Dynamic Context Misuse. Over-reliance on Templates.*

---

## Reflection
*Prompt quality and structure directly affect test quality. Simple prompts work well for trivial methods, but not for complex logic or context-dependent methods. As class complexity increases, ChatGPT's ability to produce usable tests degrades significantly.*

---

## Submission Instructions
- Save this document as a markdown file (.md)
- Zip the file
- Upload the zip file to Studip under "Submissions → Meeting 02" in your corresponding group