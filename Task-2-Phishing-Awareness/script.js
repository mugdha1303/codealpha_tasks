// ==========================================
// 1. QUIZ QUESTIONS
// ==========================================

const questions = [

    {
        question: "What is phishing?",

        answers: [
            "A method of improving internet speed",
            "A cyberattack used to steal sensitive information",
            "A programming language",
            "A type of antivirus software"
        ],

        correct: 1,

        explanation:
            "Phishing is a cyberattack where attackers trick people into revealing sensitive information."
    },

    {
        question: "Which is a warning sign of a phishing email?",

        answers: [
            "A familiar sender address",
            "A normal greeting",
            "An urgent request to verify your password",
            "A regular newsletter"
        ],

        correct: 2,

        explanation:
            "Urgent requests for passwords or personal information are common phishing indicators."
    },

    {
        question: "What should you do before clicking an unknown link?",

        answers: [
            "Click it immediately",
            "Forward it to everyone",
            "Check the URL carefully",
            "Enter your password"
        ],

        correct: 2,

        explanation:
            "Always inspect suspicious URLs before opening them."
    },

    {
        question: "What is Smishing?",

        answers: [
            "Phishing through SMS messages",
            "Phishing through phone calls",
            "A computer virus",
            "A type of firewall"
        ],

        correct: 0,

        explanation:
            "Smishing is phishing conducted through fraudulent text messages."
    },

    {
        question: "Which practice provides additional account security?",

        answers: [
            "Using the same password everywhere",
            "Sharing passwords with friends",
            "Disabling security notifications",
            "Enabling Multi-Factor Authentication"
        ],

        correct: 3,

        explanation:
            "Multi-Factor Authentication adds an additional layer of account protection."
    }

];


// ==========================================
// 2. GET HTML ELEMENTS
// ==========================================

const questionElement = document.getElementById("question");

const answerButtons = document.getElementById("answer-buttons");

const feedbackElement = document.getElementById("feedback");

const nextButton = document.getElementById("next-button");

const quizContent = document.getElementById("quiz-content");

const quizResult = document.getElementById("quiz-result");

const scoreElement = document.getElementById("score");

const restartButton = document.getElementById("restart-button");


// ==========================================
// 3. QUIZ VARIABLES
// ==========================================

let currentQuestionIndex = 0;

let score = 0;


// ==========================================
// 4. START QUIZ
// ==========================================

function startQuiz() {

    currentQuestionIndex = 0;

    score = 0;

    quizContent.hidden = false;

    quizResult.hidden = true;

    nextButton.textContent = "Next Question";

    showQuestion();

}


// ==========================================
// 5. DISPLAY QUESTION
// ==========================================

function showQuestion() {

    resetQuiz();

    const currentQuestion = questions[currentQuestionIndex];

    questionElement.textContent =
        `Question ${currentQuestionIndex + 1} of ${questions.length}: ${currentQuestion.question}`;

    currentQuestion.answers.forEach((answer, index) => {

        const button = document.createElement("button");

        button.textContent = answer;

        button.classList.add("answer-btn");

        button.addEventListener("click", () => {

            selectAnswer(index);

        });

        answerButtons.appendChild(button);

    });

}


// ==========================================
// 6. RESET PREVIOUS QUESTION
// ==========================================

function resetQuiz() {

    answerButtons.innerHTML = "";

    feedbackElement.textContent = "";

    nextButton.hidden = true;

}


// ==========================================
// 7. CHECK ANSWER
// ==========================================

function selectAnswer(selectedIndex) {

    const currentQuestion = questions[currentQuestionIndex];

    const buttons = answerButtons.querySelectorAll("button");

    const correctIndex = currentQuestion.correct;

    // Disable all answer buttons
    buttons.forEach(button => {

        button.disabled = true;

    });

    // Check selected answer
    if (selectedIndex === correctIndex) {

        score++;

        feedbackElement.textContent =
            "Correct! " + currentQuestion.explanation;

        buttons[selectedIndex].classList.add("correct");

    }

    else {

        feedbackElement.textContent =
            "Incorrect! " + currentQuestion.explanation;

        buttons[selectedIndex].classList.add("wrong");

        buttons[correctIndex].classList.add("correct");

    }

    // Show next button
    nextButton.hidden = false;

    // Update button text on final question
    if (currentQuestionIndex === questions.length - 1) {

        nextButton.textContent = "View Results";

    }

}


// ==========================================
// 8. NEXT QUESTION
// ==========================================

nextButton.addEventListener("click", () => {

    currentQuestionIndex++;

    if (currentQuestionIndex < questions.length) {

        showQuestion();

    }

    else {

        showResults();

    }

});


// ==========================================
// 9. DISPLAY FINAL RESULT
// ==========================================

function showResults() {

    quizContent.hidden = true;

    quizResult.hidden = false;

    scoreElement.textContent =
        `You scored ${score} out of ${questions.length}!`;

}


// ==========================================
// 10. RESTART QUIZ
// ==========================================

restartButton.addEventListener("click", () => {

    startQuiz();

});


// ==========================================
// 11. LIGHT / DARK MODE
// ==========================================

const themeToggle = document.getElementById("theme-toggle");

const themeIcon = themeToggle.querySelector("i");


// Load previously saved theme
const savedTheme = localStorage.getItem("phishguard-theme");


// Apply saved theme
function applyTheme(theme) {

    const isLight = theme === "light";

    document.body.classList.toggle("light-mode", isLight);

    themeIcon.className = isLight
        ? "fa-solid fa-moon"
        : "fa-solid fa-sun";

    themeToggle.setAttribute(
        "aria-label",
        isLight ? "Switch to dark mode" : "Switch to light mode"
    );

}


// Set default or saved theme
applyTheme(savedTheme === "light" ? "light" : "dark");


// Toggle theme when clicked
themeToggle.addEventListener("click", () => {

    const isLightMode =
        document.body.classList.contains("light-mode");

    const newTheme = isLightMode ? "dark" : "light";

    applyTheme(newTheme);

    localStorage.setItem("phishguard-theme", newTheme);

});


// ==========================================
// 12. INITIALIZE QUIZ
// ==========================================

startQuiz();
