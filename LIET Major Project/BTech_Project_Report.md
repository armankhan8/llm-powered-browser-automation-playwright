# Cover Page

**LLOYD INSTITUTE OF ENGINEERING & TECHNOLOGY**
**DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING**

**MAJOR PROJECT REPORT**
**(BCS-851)**

**ON** 
**"AUTONOMOUS WEB BROWSER AGENTS USING PLAYWRIGHT AND LLMs"**

Submitted in partial fulfillment of the requirements for the award of the degree of
**Bachelor of Technology** in **Computer Science & Engineering**
(Year: 4th, Semester: 8th)

**Submitted By:**
Arman Khan
(Include your roll number here)

**Project Coordinator:**
Ms. Meenu Gangwar
Project Coordinator, CSE-4th year 

**Dean:**
Prof (Dr.) Kumud Saxena 
Dean, CSE and allied branches

---

# Declaration by Candidate

I hereby declare that the project work entitled **"Autonomous Web Browser Agents using Playwright and LLMs"** submitted to the Department of Computer Science & Engineering, Lloyd Institute of Engineering & Technology, is a record of an original work done by me under the guidance of the faculty members. This project work is submitted in the partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science & Engineering. The results embodied in this thesis have not been submitted to any other University or Institute for the award of any degree or diploma.

**Name:** Arman Khan
**Date:**
**Signature:**

---

# Certificate

This is to certify that the project report entitled **"Autonomous Web Browser Agents using Playwright and LLMs"** submitted by **Arman Khan** in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science & Engineering at Lloyd Institute of Engineering & Technology, is an authentic record of the candidate's own work carried out under our supervision and guidance.

**Supervisor/Guide Signature:**
**Date:**

---

# Acknowledgement

I would like to express my deepest appreciation to all those who provided me the possibility to complete this project.  I am highly indebted to my college, Lloyd Institute of Engineering & Technology, for offering us a great platform to learn and innovate.

My deep sense of gratitude goes to our Dean, **Prof (Dr.) Kumud Saxena**, and our Project Coordinator, **Ms. Meenu Gangwar**, for their continuous encouragement, insightful comments, and immense support throughout the development of this project. Their guidance helped me in all the times of research and writing of this report.

Finally, I would like to thank my parents, friends, and peers who have continually supported and motivated me through the course of my education.

---

# Abstract

The internet relies heavily on manual human interaction to extract information, perform transactions, and navigate workflows. This project introduces an **"Autonomous Web Browser Agent"** that utilizes modern Large Language Models (LLMs) combined with Playwright, a powerful browser automation framework. The application allows users to input tasks in natural language. The system's underlying agent parses these commands, observes the browser state, captures element coordinates, and autonomously generates interaction steps (e.g., clicking, scrolling, typing) to complete the assigned task. 

The software includes a rich UI built with Gradio, offering cross-model compatibility (OpenAI, Gemini, Ollama, Anthropic), settings customization, Model Context Protocol (MCP) tool integration, and live visualization of the agent’s execution. This system drastically reduces manual web navigation efforts, demonstrating the successful integration of advanced AI reasoning with deterministic web execution frameworks.

---

# Table of Content

1. Introduction
2. Requirements and Analysis
3. Software Design
4. Database Design (Application Architecture)
5. Testing
6. Roles and Responsibility
7. Conclusion
8. Appendices

---

# List of Tables
1. Hardware and Software Requirements
2. System Test Cases (Unit & Integration)
3. Roles and Responsibilities Distribution

# List of Figures
1. Use Case Diagram
2. Data Flow Diagram (Level 0 and Level 1)
3. Activity Diagram
4. Sequence Diagram
5. Application Class Diagram
6. System Interface Snapshots

# List of Symbols
- **LLM**: Large Language Model
- **API**: Application Programming Interface
- **UI**: User Interface
- **DOM**: Document Object Model
- **MCP**: Model Context Protocol
- **WSS**: WebSocket Secure

---

# Chapter 1: Introduction

**1.1 Overview**
Web automation has traditionally been accomplished by writing hard-coded scripts that easily break when website layouts change. This project shifts the paradigm by introducing an intelligent agent. By leveraging AI (Large Language Models), the system can visually "see" and programmatically read a webpage, allowing it to interpret dynamic changes and complete tasks autonomously.

**1.2 Objective**
The primary objective of this project is to create a robust application where a user can supply an instruction in plain English (e.g., "Find the cheapest flight from Delhi to Mumbai tomorrow"), and the AI controls the Playwright framework to launch a browser, navigate to a site, input data, process results, and return the final answer. 

**1.3 Scope**
The scope involves building a web interface using Gradio, a controller for Playwright browser environments, and an AI brain that processes user requests. It limits itself to ethical web execution, ensuring user consent and allowing human intervention via an interactive UI.

---

# Chapter 2: Requirements and Analysis

**2.1 Software & Hardware Requirements**
- **Hardware:** 8GB RAM minimum, Multi-core Processor, Internet connection.
- **Software:** Python 3.10+, Google Chrome/Playwright Browsers, Gradio (WebUI), LLM API Keys (OpenAI, Gemini, etc.), Git.

**2.2 Analysis and Feasibility**
The system requires deep integration between headless browsing and asynchronous API calling. The feasibility is ensured by using Playwright's robust DOM tree extraction and passing a simplified snapshot to models like GPT-4o or Gemini-2.0, which process visual and textual inputs with high accuracy.

**2.3 Use Case Diagrams**
*(Note for Canva: Draw a simple actor and bubble diagram with the following relationships)*
- **User (Actor):** 
  - Configures Agent Settings (Select LLM model, input API key).
  - Starts Task (Inputs natural language query).
  - Provides Human Assistance (when AI is stuck).
  - Stops/Pauses Task.
- **Agent System (Actor):**
  - Synthesizes DOM content.
  - Generates Browser Actions.
  - Takes Screenshots.
  - Reports final output or errors to the User.

---

# Chapter 3: Software Design

**3.1 Data Flow Diagrams (DFD)**
- **Level 0 (Context Diagram):** 
  User sends a "Task Prompt" -> [ Autonomous Browser System ] -> System returns "Execution history and Final Result".
- **Level 1:**
  1. User -> Gradio UI (Settings & Task).
  2. Gradio UI -> Agent Controller.
  3. Agent Controller -> Playwright Browser Context (Extracts Page elements & Screenshot).
  4. Agent Controller -> LLM Provider (Sends Prompt + DOM + Image).
  5. LLM Provider -> Agent Controller (Returns JSON determining next Action: Click/Type/Scroll).
  6. Agent Controller -> Playwright Browser (Executes Action).

**3.2 Activity Diagram**
*(Note for Canva: Represent as a flowchart)*
1. Start.
2. Initialize Browser Environment & Web UI.
3. User Inputs prompt & clicks Start.
4. Agent views current web page via Playwright.
5. Sends state to LLM.
6. Does the LLM conclude the task is complete?
   - Yes -> Display result to user -> End.
   - No -> Determine next action (e.g. click element #5).
7. Execute Action on browser.
8. Loop back to step 4.

**3.3 Sequence Diagram**
*(Note for Canva: Represent as actors communicating over time)*
- User -> WebUI: Submit Task
- WebUI -> WebuiManager: run_agent_task(Task)
- WebuiManager -> CustomBrowser: new_context()
- WebuiManager -> BrowserUseAgent: step()
- BrowserUseAgent -> LLM: invoke(DOM details)
- LLM -> BrowserUseAgent: Return Action (e.g., Click Button)
- BrowserUseAgent -> CustomBrowser: execute(Click)
- WebuiManager -> WebUI: Stream live Screenshot and Action Log
- BrowserUseAgent -> WebuiManager: Task Done

---

# Chapter 4: Database Design / App Architecture

*(Note: As this application does not rely heavily on a traditional relational database, the "Database Design" translates to the Application Architecture & State Management).*

**4.1 Architectural Design**
The application uses a state-driven architecture rather than a persistent database. It maintains:
- **Browser State:** Active tabs, URLs, HTML DOM.
- **Agent State:** Action history list, consecutive failure count, task UUID.
- **Session Settings Data:** Stored temporarily in JSON format to track MCP rules and LLM settings across Gradio sessions.

**4.2 Class Structure (Application Logic)**
- **WebuiManager:** Central state container holding references to the UI components, active Agent, active Browser, controller, and interaction history. 
- **BrowserUseAgent:** Core logic unit implementing action loops, error handling, checking limits, and logging.
- **CustomController:** The action registry where commands like "click," "type," and custom commands (like "Ask Human Assistant") reside.
- **LLM_Provider:** Factory methods returning initialized models (`ChatOpenAI`, `ChatOllama`, `ChatGoogleGenerativeAI`).

---

# Chapter 5: Testing

**5.1 Test Suites & Test Cases**
Thorough unit and system testing was performed.
- **Test Case 1 (Settings Validation):** Start agent without entering LLM API key. 
  - *Expected:* Error boundary triggers; system prompts user in UI.
- **Test Case 2 (Basic Navigation):** Input "Go to google.com". 
  - *Expected:* Playwright opens Chromium, navigates successfully, logs action.
- **Test Case 3 (AI Fallback - Human Interruption):** Agent encounters a complex Captcha.
  - *Expected:* Agent invokes the "Ask for Assistant" action; UI pauses execution and prompts User to manually clear the Captcha, then resume.
- **Test Case 4 (DOM Extraction Limit):** Loading an extremely heavy dynamic webpage.
  - *Expected:* The custom DOM extractor condenses interactive elements into a lightweight tree to prevent LLM Token limits from overflowing.

**5.2 Snapshots**
*(Note for Canva: You should attach actual screenshots of your project here)*
- Image 1: Main User Interface showing Chatbot, Settings sidebar, and Prompt input.
- Image 2: Live Browser View displaying the agent clicking an element.
- Image 3: Agent Configuration settings showing Temperature, Vision toggles, and Provider options.

---

# Chapter 6: Roles and Responsibility

This major project was executed as an individual endeavor/team endeavor. The core responsibilities involved:
- **System Architecture & Setup:** configuring the virtual environment, Python dependencies, and Playwright execution environment.
- **Frontend Development:** Designing the Gradio Interface, adding custom themes, handling asynchronous streaming of logs and UI updates.
- **Backend/AI Logic:** Integrating the LangChain framework, structuring the LLM provider factory logic (managing deepseek, ollama, gemini etc.).
- **Testing & Debugging:** Ensuring the asynchronous loops don't block the UI, managing browser crash scenarios, preventing CPU spinning during paused states.

---

# Chapter 7: Conclusion
The development of the "Autonomous Web Browser Agents using Playwright and LLMs" proves that generative AI possesses structural reasoning capabilities mature enough to control deterministic software environments. By converting complex DOM models into condensed textual representations, an LLM can effectively browse the internet like a human. 

The integration of Gradio provides a highly interactive loop where users can monitor and intervene when needed. Future improvements can involve integrating stronger visual models, multi-agent frameworks to solve sub-tasks simultaneously, and cloud-hosted containerized scaling. This project establishes a solid foundation for automating tedious online tasks using modern AI techniques.

---

# Appendices

**Appendix A: Tools and Technologies Used**
- Python 3.10
- Playwright (for asynchronous browser automation)
- Gradio (for rapid Web App UI development)
- LangChain / LangGraph (for LLM tool calling architecture)
- Model APIs (OpenAI, Google Gemini, Anthropic, Ollama local servers)

**Appendix B: Code Execution Snippet**
To run the project locally:
```bash
python main.py --ip 127.0.0.1 --port 7788 --theme Ocean
```

(End of Report)
