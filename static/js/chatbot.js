document.addEventListener("DOMContentLoaded", function() {
    const faqs = {
        "hola": "¡Hola! Soy tu asistente virtual de TechSupport Cloud. ¿En qué puedo ayudarte?",
        "servicios": "Ofrecemos mantenimiento de computadoras, reparación de laptops, instalación de software, soporte remoto, configuración de redes y diagnóstico técnico.",
        "horarios": "Nuestro horario de atención es de Lunes a Viernes de 9:00 AM a 6:00 PM.",
        "contacto": "Puedes contactarnos a través del formulario en nuestra página de contacto, o llamarnos al (555) 123-4567.",
        "soporte remoto": "Para soporte remoto, por favor agenda una cita a través de nuestra página de contacto y uno de nuestros técnicos se conectará contigo."
    };

    const chatbotToggler = document.createElement('div');
    chatbotToggler.id = 'chatbot-toggler';
    chatbotToggler.innerHTML = `
        <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8 text-white" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.837 8.837 0 01-4.41-1.162l-2.43.81a1 1 0 01-1.155-1.155l.81-2.43A8.837 8.837 0 012 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM4.41 15.84l1.898-.632a6.843 6.843 0 003.692 1.042c3.456 0 6.25-2.686 6.25-6s-2.794-6-6.25-6-6.25 2.686-6.25 6c0 1.36.461 2.613 1.252 3.644l-.632 1.898z" clip-rule="evenodd" />
        </svg>
    `;
    chatbotToggler.className = 'fixed bottom-5 right-5 bg-blue-600 p-3 rounded-full shadow-lg cursor-pointer hover:bg-blue-700 transition-colors';
    document.body.appendChild(chatbotToggler);

    const chatContainer = document.createElement('div');
    chatContainer.id = 'chat-container';
    chatContainer.className = 'hidden fixed bottom-20 right-5 w-80 bg-white rounded-lg shadow-xl border border-gray-200 flex flex-col';
    chatContainer.innerHTML = `
        <div id="chat-header" class="bg-blue-600 text-white p-3 rounded-t-lg">
            <p class="font-bold">Asistente Virtual</p>
        </div>
        <div id="chat-messages" class="flex-1 p-4 overflow-y-auto h-64">
            <!-- Messages will appear here -->
        </div>
        <div id="chat-input-container" class="border-t p-2 flex">
            <input type="text" id="chat-input" class="flex-1 border rounded-md px-2 py-1" placeholder="Escribe tu pregunta...">
            <button id="chat-send" class="ml-2 bg-blue-600 text-white px-4 py-1 rounded-md hover:bg-blue-700">Enviar</button>
        </div>
    `;
    document.body.appendChild(chatContainer);

    const chatInput = document.getElementById('chat-input');
    const chatSend = document.getElementById('chat-send');
    const chatMessages = document.getElementById('chat-messages');

    chatbotToggler.addEventListener('click', () => {
        chatContainer.classList.toggle('hidden');
        if (!chatContainer.classList.contains('hidden')) {
            addMessage('bot', '¡Hola! ¿Cómo puedo ayudarte hoy?');
        }
    });

    chatSend.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function sendMessage() {
        const userMessage = chatInput.value.trim().toLowerCase();
        if (userMessage === '') return;

        addMessage('user', chatInput.value.trim());
        chatInput.value = '';

        setTimeout(() => {
            const botResponse = getBotResponse(userMessage);
            addMessage('bot', botResponse);
        }, 500);
    }

    function addMessage(sender, message) {
        const messageElement = document.createElement('div');
        messageElement.className = `mb-2 ${sender === 'user' ? 'text-right' : 'text-left'}`;
        
        const bubble = document.createElement('div');
        bubble.textContent = message;
        bubble.className = `inline-block px-3 py-2 rounded-lg ${sender === 'user' ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-800'}`;
        
        messageElement.appendChild(bubble);
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function getBotResponse(message) {
        let response = "Lo siento, no entendí tu pregunta. Intenta con 'servicios', 'horarios' o 'contacto'.";
        
        for (const key in faqs) {
            if (message.includes(key)) {
                response = faqs[key];
                break;
            }
        }
        return response;
    }
});