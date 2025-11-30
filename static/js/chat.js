// Chat functionality for AI Healthcare Assistant

let symptoms = [];

// Send message function
async function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Disable input and button
    input.disabled = true;
    document.getElementById('send-btn').disabled = true;
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    
    // Clear input
    input.value = '';
    
    try {
        // Send to backend
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        
        if (data.response) {
            // Add bot response
            addMessageToChat(data.response, 'bot');
        }
        
        // Update symptoms
        if (data.symptoms) {
            symptoms = data.symptoms;
            updateSymptomsDisplay();
        }
        
    } catch (error) {
        console.error('Error sending message:', error);
        addMessageToChat('Sorry, I encountered an error. Please try again.', 'bot');
    } finally {
        // Re-enable input and button
        input.disabled = false;
        document.getElementById('send-btn').disabled = false;
        input.focus();
    }
}

// Add message to chat UI
function addMessageToChat(message, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'chat-message flex ' + (sender === 'user' ? 'justify-end' : 'justify-start');
    
    if (sender === 'user') {
        messageDiv.innerHTML = `
            <div class="flex items-start space-x-3 max-w-xs md:max-w-md">
                <div class="bg-green-500 text-white rounded-2xl rounded-tr-none px-4 py-3 shadow-md">
                    <p class="text-sm">${escapeHtml(message)}</p>
                </div>
                <div class="bg-green-100 rounded-full p-2">
                    <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
                    </svg>
                </div>
            </div>
        `;
    } else {
        messageDiv.innerHTML = `
            <div class="flex items-start space-x-3 max-w-xs md:max-w-md">
                <div class="bg-blue-100 rounded-full p-2">
                    <svg class="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
                    </svg>
                </div>
                <div class="bg-blue-500 text-white rounded-2xl rounded-tl-none px-4 py-3 shadow-md">
                    <p class="text-sm">${escapeHtml(message)}</p>
                </div>
            </div>
        `;
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Update symptoms display
function updateSymptomsDisplay() {
    const symptomsDiv = document.getElementById('symptoms-collected');
    const symptomsList = document.getElementById('symptoms-list');
    const diagnosisBtn = document.getElementById('get-diagnosis-btn');
    
    if (symptoms.length > 0) {
        symptomsDiv.classList.remove('hidden');
        symptomsList.textContent = symptoms.join(', ');
        diagnosisBtn.classList.remove('hidden');
    } else {
        symptomsDiv.classList.add('hidden');
        diagnosisBtn.classList.add('hidden');
    }
}

// Get diagnosis
async function getDiagnosis() {
    if (symptoms.length === 0) {
        alert('Please describe your symptoms first.');
        return;
    }
    
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        if (response.ok) {
            // Redirect to results page
            window.location.href = '/results';
        } else {
            alert('Error getting diagnosis. Please try again.');
        }
    } catch (error) {
        console.error('Error getting diagnosis:', error);
        alert('Error getting diagnosis. Please try again.');
    }
}

// Reset chat
async function resetChat() {
    if (confirm('Are you sure you want to reset the chat? All collected symptoms will be cleared.')) {
        try {
            await fetch('/api/reset', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            // Clear chat UI
            const chatMessages = document.getElementById('chat-messages');
            chatMessages.innerHTML = `
                <div class="chat-message flex justify-start">
                    <div class="flex items-start space-x-3 max-w-xs md:max-w-md">
                        <div class="bg-blue-100 rounded-full p-2">
                            <svg class="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
                            </svg>
                        </div>
                        <div class="bg-blue-500 text-white rounded-2xl rounded-tl-none px-4 py-3 shadow-md">
                            <p class="text-sm">Chat reset! Please describe your symptoms to begin.</p>
                        </div>
                    </div>
                </div>
            `;
            
            symptoms = [];
            updateSymptomsDisplay();
        } catch (error) {
            console.error('Error resetting chat:', error);
        }
    }
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // Focus input on load
    const input = document.getElementById('user-input');
    if (input) {
        input.focus();
    }
    
    // Add event listener for get diagnosis button
    const diagnosisBtn = document.getElementById('get-diagnosis-btn');
    if (diagnosisBtn) {
        diagnosisBtn.addEventListener('click', getDiagnosis);
    }
});

