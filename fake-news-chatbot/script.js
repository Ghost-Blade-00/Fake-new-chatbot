async function sendMessage() {
    let text = document.getElementById("inputText").value;

    let response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    });

    let data = await response.json();

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `
        <p><b>You:</b> ${text}</p>
        <p><b>Bot:</b> ${data.prediction} (${(data.confidence*100).toFixed(2)}%)</p>
        <p><b>Explanation:</b> ${data.explanation}</p>
        <p><b>Sources:</b> ${data.sources.join(", ")}</p>
        <hr>
    `;
}
