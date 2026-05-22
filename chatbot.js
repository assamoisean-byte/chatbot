const express = require("express");
const app = express();

app.use(express.json());

function detectIntent(message) {
    const text = message.toLowerCase();

    if (text.includes("headache")) return "headache";
    if (text.includes("fever")) return "fever";
    if (text.includes("dehydration")) return "dehydration";
    if (text.includes("hi") || text.includes("hello")) return "greeting";
    if (text.includes("chest pain")) return "emergency";

    return "unknown";
}

function getResponse(intent) {
    const responses = {
        greeting: "Hello! I'm a simple healthcare chatbot. How can I help today?",
        headache: "Headaches are common and often caused by stress or dehydration. If the pain is severe or lasts more than 24 hours, consider speaking with a healthcare professional.",
        fever: "A fever is usually a sign your body is fighting an infection. Stay hydrated and rest. Seek medical help if the fever is very high or lasts more than 48 hours.",
        dehydration: "Dehydration happens when your body loses more fluids than it takes in. Drink water and rest. Seek help if symptoms are severe.",
        emergency: "Chest pain can be serious. Please seek medical attention immediately.",
        unknown: "I'm not sure about that yet, but I can help with common symptoms like headaches, fever, or dehydration."
    };

    return responses[intent];
}

app.post("/chat", (req, res) => {
    const userMessage = req.body.message || "";
    const intent = detectIntent(userMessage);
    const response = getResponse(intent);

    res.json({ response });
});

app.listen(3000, () => console.log("Healthcare chatbot running on port 3000"));
