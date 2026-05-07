# Cover Page

**Title:** AI-Powered Autonomous Web Browser Agent
**Course:** BTech Project-II (BCS-851)
**Major Project Report**

**Submitted To:**
Ms Meenu Gangwar (Project Coordinator, CSE-4th year)
Prof (Dr.) Kumud Saxena (Dean, CSE and allied branches)

**Institution:**
Lloyd Institute of Engineering & Technology
Department of Computer Science & Engineering
Fourth Year (Semester Eight)

**Submitted By:**
Arman Khan - 2201531540009
Sameer khan - 2201531540025

---

# Declaration by Candidate
We hereby declare that the project report entitled "AI-Powered Autonomous Web Browser Agent" submitted to Lloyd Institute of Engineering & Technology is a properly documented record of our own original work. This project has not been submitted previously for any other degree, diploma, or certification at any other university or institute.

**(Signatures)**
Arman Khan: ______________
Sameer khan: ______________

---

# Certificate
This is to certify that the major project report entitled "AI-Powered Autonomous Web Browser Agent" is a bona fide record of work carried out successfully by Arman Khan and Sameer khan. They have completed this project under my direct guidance and supervison, in partial fulfillment of the requirements for the Eighth Semester B.Tech degree in Computer Science & Engineering.

**(Signature of Guide/Coordinator)**
Ms Meenu Gangwar
Project Coordinator, CSE-4th year
Lloyd Institute of Engineering & Technology

---

# Acknowledgement
We would like to express our deepest gratitude to our project coordinator, Ms Meenu Gangwar, and our Dean, Prof (Dr.) Kumud Saxena, for their invaluable guidance, constant motivation, and support throughout the development of this project. 

We are also extremely thankful to our college, Lloyd Institute of Engineering & Technology, for providing us with the resources needed to build this software. Finally, we want to thank our families and friends for their continuous encouragement and help during this incredible learning journey.

---

# Abstract

In today's fast-moving digital world, humans spend countless hours doing repetitive and boring tasks on the internet—like searching for information, filling out forms, or downloading files. Our project, the **AI-Powered Autonomous Web Browser Agent**, is a smart software designed to solve this problem. 

Instead of you manually clicking and typing on your computer, you can simply tell our AI what to do in plain, everyday English. For example, you can tell it: "Go to YouTube, search for a cooking tutorial, and play the first video." 

The AI works by looking at the screen exactly like a human does. It understands where the buttons, search bars, and links are located. It then automatically takes control, moving the mouse and typing on the keyboard to finish the job for you. By using powerful "AI Brains" like ChatGPT and Gemini, our software makes navigating the web completely hands-free, saving users massive amounts of time and effort.

---

# Table of Content
1. Chapter 1: Introduction
2. Chapter 2: Requirements and Analysis
3. Chapter 3: Software Design
4. Chapter 4: Database Design
5. Chapter 5: Testing
6. Chapter 6: Roles and Responsibility
7. Chapter 7: Conclusion
8. Appendices

---

# List of Tables and Figures
- Figure 2.1: Use Case Diagram of User and AI Agent
- Figure 3.1: Data Flow Diagram (DFD) of Task Execution
- Figure 3.2: Activity Flow Diagram
- Figure 3.3: Sequence Diagram of AI Communication
- Figure 4.1: Class Diagram of Agent Dashboard
- Figure 5.1: Web Dashboard Screen Snapshots
- Table 5.1: Test Suites and Test Cases

# List of Symbols
- AI: Artificial Intelligence
- LLM: Large Language Model (The brain of the smart AI)
- UI: User Interface (The simple dashboard the user sees)
- API: Application Programming Interface (The bridge between different software)
- DOM: Document Object Model (The hidden structure of a website)

---

# Chapter 1: Introduction

## 1.1 What is this Project?
Normally, making a computer do automatic web tasks requires a lot of hard coding. If a website changes its button colors or page layout even slightly, the old code immediately breaks and stops working. 

We fixed this old problem by giving the browser an "AI Brain". The AI takes screenshots of the website in real-time. It analyzes the images to figure out exactly what to click, even if the website completely changes its design. It is adaptable and smart.

## 1.2 Our Main Goals
- **Make it Simple:** Anyone can use our software just by typing normal English sentences. There is zero coding required for the user.
- **Smart Vision & Adaptation:** The AI can literally "see" the page layout and adapt to updates automatically.
- **Save Time for Humans:** It automates boring, daily manual tasks so people can focus on more important creative work.

---

# Chapter 2: Requirements and Analysis

## 2.1 Minimum Requirements
To run this software smoothly, we need the following setup:
- **Hardware Needed:** A standard modern laptop (Intel i5 processor or equivalent, 8GB RAM, and a stable internet connection).
- **Software Needed:** Python (the core programming language) and Playwright (a tool that lets Python control the Chrome browser).
- **Security Keys:** An API Key from OpenAI (ChatGPT) or Google Gemini to activate the AI brain.

## 2.2 Use Case Diagrams & Real Scenarios
A Use Case Diagram shows how the user interacts with the system. Here is a simple breakdown of how it works in action:

1. **Setup Phase:** The user opens the web application dashboard and securely enters their secret API Key.
2. **Command Phase:** The user types a simple instruction. Example: *"Search for the latest news about space exploration on Google and summarize the top article."*
3. **Execution Phase:** 
   - The AI automatically opens a new Google Chrome tab.
   - It types the query into the search engine.
   - It reads the search results, clicks the best article, summarizes it, and prints the final answer back to the user on the dashboard.

---

# Chapter 3: Software Design

To build the software correctly, we designed visual blueprints. 

## 3.1 Data Flow Diagrams (DFD)
The Data Flow Diagram shows how information moves in our app. 
1. The text instruction flows from the User to the UI Dashboard.
2. The Dashboard sends the text to the AI Brain.
3. The AI Brain sends clicking/typing commands to the Browser Controller.
4. The Browser Controller operates the website and sends a picture back to the AI.

## 3.2 Activity Diagram
This shows the step-by-step looping process:
1. User enters command -> Clicks "Submit Run".
2. System opens Google Chrome.
3. System sends a fresh screenshot and page map to the AI.
4. AI tells the system: "Click the Search Box".
5. System clicks the box.
6. System sends the new screenshot to the AI to verify the click worked.
7. AI tells the system: "Type the word Delhi Weather".
8. This visual loop repeats until the AI realizes the entire task is 100% complete.

## 3.3 Sequence Diagram
This represents the timeline of how the parts talk to each other. The User asks the WebUI for help. The WebUI wakes up the Agent. The Agent talks back and forth with the LLM API (ChatGPT/Gemini) and the Playwright Browser until it is time to return the final answer to the User.

---

# Chapter 4: Database Design

Since our AI Web Agent focuses on real-time internet browsing rather than storing massive user databases locally, our design focuses on the architectural models needed to run the app.

## 4.1 ER Diagram & Class Models
Instead of a traditional SQL Database ER Diagram for Windows apps, our software uses **Class Diagrams** to manage memory and history:
- **Session History Class:** Saves all the past chats and screenshots during a running session so the user can see a cool "replay" of what the AI did.
- **Agent Settings Class:** Stores the user's preferred options, like which LLM Model they want to use (GPT-4 vs Gemini), what temperature (creativity level) they prefer, and Window Screen Size.
- **Configuration Storage:** Keeps API keys and browser directory paths saved safely in simple JSON/Env configuration files, acting as a lightweight local database.

---

# Chapter 5: Testing

Software is not complete without rigorous testing to ensure it doesn't crash.

## 5.1 Test Suites and Test Cases
We created comprehensive Test Cases to verify the AI's accuracy.

| Test Case ID | Test Goal (What we commanded) | Expected Action | Final Result |
|---|---|---|---|
| TC-01 | Ask AI to open Google and search "Cats" | AI should open a new tab, find the text box, type "Cats", and press Enter. | **Pass** |
| TC-02 | Ask AI to play a specific song on YouTube | AI should navigate to Youtube, click the search bar, handle the dropdowns, and play the first video. | **Pass** |
| TC-03 | Provide an invalid or fake API Key | System should immediately stop and gently show an error message asking the user to update their key. | **Pass** |
| TC-04 | Ask AI to perform a task impossible without human help | AI should pause and trigger the "Ask Assistant" feature, requesting human input. | **Pass** |

## 5.2 Snapshots
*(During the presentation, actual visual screenshots of the tool will be placed here.)*
- **Snapshot 1:** The easy-to-use Gradio Web Dashboard with the Chat Window.
- **Snapshot 2:** Real-time generation of a GIF showing the AI navigating a shopping website automatically.

---

# Chapter 6: Roles and Responsibility

Our team divided the work equally to ensure the best possible results.

**Arman Khan (Roll: 2201531540009): Back-End & Core Logic**
- Handled the heavy Python programming and asynchronous core logic.
- Managed the AI API Integrations (connecting and optimizing ChatGPT and Gemini).
- Built the crucial "Worker Controller" that translates AI text commands into safe, smooth browser cursor movements and clicks.

**Sameer khan (Roll: 2201531540025): Front-End UI, Testing & Design**
- Designed and built the beautiful, responsive Web Interface using Gradio.
- Implemented the Settings panels, dark mode themes, and chat history windows.
- Executed the detailed Test Cases, debugged UI errors, and prepared the final project report documentation and presentations.

---

# Chapter 7: Conclusion

This project successfully proves that the future of browsing the internet shouldn't be human "click-and-drag." It should be natural human language. You should simply tell your personal AI assistant what you need, and comfortably watch it do the hard work for you. 

We successfully turned complex coding automations into simple, plain English tasks that families, friends, and regular users can easily use. By bridging the gap between advanced Large Language Models and modern web browsers, our Autonomous Agent creates a more accessible, faster, and stress-free internet experience for everyone.

---

# Appendices

### Key Technologies & Tools Used:
- **Core Languages:** Python 3
- **Automation Engine:** Microsoft Playwright (for reliable browser control)
- **UI Framework:** Gradio (for building the modern web dashboard)
- **AI Tooling:** LangChain (to structure AI reasoning)
- **AI Brains:** OpenAI API (GPT-4) & Google Gemini Extensions

### How to Run the Software:
To start the application, the user simply runs the following command in their terminal:
`python3 main.py --ip 127.0.0.1 --port 7788` 
This launches the local server, and the dashboard can be accessed through any normal web browser.
