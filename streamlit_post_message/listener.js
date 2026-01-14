(function() {
    function handleMessage(event) {
        console.log("Receiving a new event: ", event.data);
        if (event.data.requestId === "123") {
            const receivedMessage = JSON.stringify(event.data);
            if (isJsonString(receivedMessage)) {
                const externalMessage = JSON.parse(receivedMessage);

                window.parent.externalMessage = externalMessage;
                console.log("message received: ", externalMessage);

                // window.parent.removeEventListener('message', handleMessage);
                // console.log("Removing handleMessage EventListener")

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

    window.parent.doit =function ()   {
        console.log("Sending message to parent window")
        window.parent.parent.postMessage({type:'getAllTemplates',requestId:"123"}, '*');

    }
    window.parent.addEventListener('message', handleMessage);
    window.parent.parent.postMessage({type:'getAllTemplates',requestId:"123"}, '*');
    console.log("Ack sent to the parent window");
    console.log(window.location.href)
})();