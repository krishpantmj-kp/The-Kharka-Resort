/**
 * The Kharka Resort Assistant — Client Chatbot Widget
 */

document.addEventListener('DOMContentLoaded', () => {
  const trigger = document.getElementById('assistantTrigger');
  const modal = document.getElementById('assistantModal');
  const closeBtn = document.getElementById('assistantClose');
  const form = document.getElementById('assistantForm');
  const input = document.getElementById('assistantInput');
  const messagesContainer = document.getElementById('assistantMessages');
  const suggestionsContainer = document.getElementById('assistantSuggestions');

  if (!trigger || !modal) return;

  function toggleModal() {
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) {
      input.focus();
    }
  }

  trigger.addEventListener('click', toggleModal);
  if (closeBtn) closeBtn.addEventListener('click', toggleModal);

  function appendMessage(text, sender, actionLabel = '', actionUrl = '') {
    const msgDiv = document.createElement('div');
    msgDiv.className = `chat-msg ${sender === 'user' ? 'chat-msg-user' : 'chat-msg-bot'}`;
    msgDiv.textContent = text;

    if (actionLabel && actionUrl) {
      const actionLink = document.createElement('a');
      actionLink.className = 'chat-action-btn';
      actionLink.href = actionUrl;
      actionLink.textContent = actionLabel;
      msgDiv.appendChild(document.createElement('br'));
      msgDiv.appendChild(actionLink);
    }

    messagesContainer.appendChild(msgDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
  }

  async function sendMessage(query) {
    if (!query || !query.trim()) return;
    appendMessage(query, 'user');
    input.value = '';

    try {
      const res = await fetch('/assistant/ask/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: query })
      });

      const data = await res.json();
      appendMessage(data.reply, 'bot', data.action_label, data.action_url);
    } catch (err) {
      appendMessage('Sorry, I could not reach the server. Please check your connection or contact our front desk.', 'bot');
    }
  }

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      sendMessage(input.value);
    });
  }

  if (suggestionsContainer) {
    suggestionsContainer.addEventListener('click', (e) => {
      if (e.target.classList.contains('suggestion-pill')) {
        const query = e.target.getAttribute('data-query');
        sendMessage(query);
      }
    });
  }
});
