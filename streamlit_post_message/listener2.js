(function() {
    function handleMessage(event) {
        console.log("Receiving a new event: ", event.data);
        if (event.data.requestId === "{REQID}") {
            const receivedMessage = JSON.stringify(event.data);
            if (isJsonString(receivedMessage)) {
                const externalMessage = JSON.parse(receivedMessage);

                window.parent.externalMessage{REQID} = externalMessage;
                console.log("message received: ", externalMessage);

                window.removeEventListener('message', handleMessage);
                console.log("Removing handleMessage EventListener")

            } else {
                console.log("Received message is not a valid JSON string:", receivedMessage);
            }
        }
    }

    function isJsonString(str) {
        try {
            JSON.parse(str);
        } catch (e) {
            return false;
        }
        return true;
    }

    window.addEventListener('message', handleMessage);
    console.log("Event listener added");
    {ACTION}
})();