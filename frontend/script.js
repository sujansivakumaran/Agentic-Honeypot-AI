async function sendMessage() {

    let msg = document.getElementById("message").value;

    if(msg.trim() === ""){
        alert("Enter message first 😭");
        return;
    }

    let data = {
        conversation_id: "conv_" + Math.floor(Math.random()*10000),
        message: msg,
        timestamp: new Date().toISOString()
    };

    try{
        let response = await fetch("http://127.0.0.1:8000/honeypot",{
            method:"POST",
            headers:{
                "Content-Type":"application/json",
                "x-api-key":"test-secret-key"
            },
            body:JSON.stringify(data)
        });

        let result = await response.json();
        showResult(result);

    }catch(e){
        alert("Backend not running bro 😭");
    }
}

 
async function runMock(){
    try{
        let response = await fetch("http://127.0.0.1:8000/mock-scam");
        let result = await response.json();
        showResult(result);
    }catch(e){
        alert("Mock API not working 😭");
    }
}
 
function showResult(result){
    document.getElementById("result").innerHTML = `
        <h2>🚨 Scam Detected: ${result.scam_detected}</h2>
        <p><b>Scam Type:</b> ${result.scam_type}</p>
        <p><b>Confidence:</b> ${result.confidence_score}</p>
        <p><b>Agent Reply:</b> ${result.agent_reply}</p>

        <h3>🧲 Extracted Intelligence</h3>
        <p><b>UPI IDs:</b> ${result.extracted_intelligence.upi_ids}</p>
        <p><b>Bank Accounts:</b> ${result.extracted_intelligence.bank_accounts}</p>
        <p><b>Links:</b> ${result.extracted_intelligence.phishing_links}</p>
    `;
}
