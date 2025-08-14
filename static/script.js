// DOM Elements
const welcomeScreen = document.getElementById('welcome-screen');
const examScreen = document.getElementById('exam-screen');
const resultsScreen = document.getElementById('results-screen');
const startBtn = document.getElementById('start-btn');
const submitBtn = document.getElementById('submit-btn');
const restartBtn = document.getElementById('restart-btn');
const questionContainer = document.getElementById('question-container');
const timerElement = document.getElementById('time');

// Timer variables
let timer;
let timeLeft = 600; // 10 minutes in seconds

// User answers
let userAnswers = {};

// Event Listeners
startBtn.addEventListener('click', startExam);
submitBtn.addEventListener('click', submitExam);
restartBtn.addEventListener('click', restartExam);

// Start the exam
function startExam() {
    welcomeScreen.classList.add('hidden');
    examScreen.classList.remove('hidden');
    loadQuestions();
    startTimer();
}

// Load questions from the backend
function loadQuestions() {
    fetch('/api/exam/questions')
        .then(response => response.json())
        .then(questions => {
            displayQuestions(questions);
            submitBtn.classList.remove('hidden');
        })
        .catch(error => {
            console.error('Error loading questions:', error);
            questionContainer.innerHTML = '<p>Error loading questions. Please try again.</p>';
        });
}

// Display questions on the page
function displayQuestions(questions) {
    questionContainer.innerHTML = '';
    
    questions.forEach((question, index) => {
        const questionElement = document.createElement('div');
        questionElement.className = 'question';
        questionElement.innerHTML = `
            <div class="question-text">${index + 1}. ${question.text}</div>
            <div class="option">
                <input type="radio" name="question-${question.id}" id="q${question.id}-a" value="a">
                <label for="q${question.id}-a">${question.option_a}</label>
            </div>
            <div class="option">
                <input type="radio" name="question-${question.id}" id="q${question.id}-b" value="b">
                <label for="q${question.id}-b">${question.option_b}</label>
            </div>
            <div class="option">
                <input type="radio" name="question-${question.id}" id="q${question.id}-c" value="c">
                <label for="q${question.id}-c">${question.option_c}</label>
            </div>
            <div class="option">
                <input type="radio" name="question-${question.id}" id="q${question.id}-d" value="d">
                <label for="q${question.id}-d">${question.option_d}</label>
            </div>
        `;
        questionContainer.appendChild(questionElement);
        
        // Add event listeners to radio buttons
        const radioButtons = questionElement.querySelectorAll('input[type="radio"]');
        radioButtons.forEach(radio => {
            radio.addEventListener('change', function() {
                userAnswers[question.id] = this.value;
            });
        });
    });
}

// Start the timer
function startTimer() {
    timeLeft = 600; // Reset to 10 minutes
    updateTimerDisplay();
    
    timer = setInterval(() => {
        timeLeft--;
        updateTimerDisplay();
        
        if (timeLeft <= 0) {
            clearInterval(timer);
            submitExam();
        }
    }, 1000);
}

// Update timer display
function updateTimerDisplay() {
    const minutes = Math.floor(timeLeft / 60);
    const seconds = timeLeft % 60;
    timerElement.textContent = `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;
}

// Submit the exam
function submitExam() {
    clearInterval(timer);
    
    // Collect any remaining answers
    const unansweredQuestions = document.querySelectorAll('input[type="radio"]:checked');
    unansweredQuestions.forEach(radio => {
        const questionId = radio.name.split('-')[1];
        if (!userAnswers[questionId]) {
            userAnswers[questionId] = radio.value;
        }
    });
    
    // Send answers to backend
    fetch('/api/exam/submit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ answers: userAnswers })
    })
    .then(response => response.json())
    .then(results => {
        displayResults(results);
    })
    .catch(error => {
        console.error('Error submitting exam:', error);
        resultsScreen.innerHTML = '<p>Error submitting exam. Please try again.</p>';
    });
}

// Display results
function displayResults(results) {
    examScreen.classList.add('hidden');
    resultsScreen.classList.remove('hidden');
    
    const resultsContainer = document.getElementById('results-container');
    resultsContainer.innerHTML = `
        <div class="results-summary">
            <h3>Exam Completed!</h3>
            <p>Total Questions: ${results.total_questions}</p>
            <p>Correct Answers: ${results.correct_answers}</p>
            <p>Percentage: ${results.percentage}%</p>
        </div>
    `;
}

// Restart the exam
function restartExam() {
    resultsScreen.classList.add('hidden');
    welcomeScreen.classList.remove('hidden');
    userAnswers = {};
    
    // Clear selected radio buttons
    const radioButtons = document.querySelectorAll('input[type="radio"]');
    radioButtons.forEach(radio => {
        radio.checked = false;
    });
}