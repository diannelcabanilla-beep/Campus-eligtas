// =====================================
// CAMPUS E-LIGTAS MAIN JAVASCRIPT
// =====================================


// System Loading Message

document.addEventListener("DOMContentLoaded", function(){

    console.log(
        "Campus E-LIGTAS System Loaded Successfully"
    );

});



// =====================================
// Emergency Verification
// =====================================


function confirmAlert(){

    let result = confirm(
        "Confirm this emergency alert and forward to DRRM Team?"
    );


    if(result){

        alert(
            "Emergency confirmed. DRRM Team has been notified."
        );


        updateAlertStatus("Confirmed");

    }

}




function rejectAlert(){

    let result = confirm(
        "Reject this emergency alert?"
    );


    if(result){

        alert(
            "Alert rejected and recorded."
        );


        updateAlertStatus("Rejected");

    }

}





function updateAlertStatus(status){


    let statusElement =
    document.getElementById("alertStatus");


    if(statusElement){

        statusElement.innerHTML = status;

    }


}






// =====================================
// Notification System
// =====================================


function showNotification(message,type){


    let notification =
    document.createElement("div");


    notification.className =
    "alert alert-" + type;


    notification.innerHTML =
    message;


    document.body.prepend(notification);



    setTimeout(function(){

        notification.remove();

    },3000);



}





// =====================================
// Logout Confirmation
// =====================================


function logout(){


    let confirmLogout =
    confirm(
        "Are you sure you want to logout?"
    );


    if(confirmLogout){

        window.location.href =
        "index.html";

    }


}





// =====================================
// Current Date and Time
// =====================================


function displayDate(){


    let date =
    new Date();


    let element =
    document.getElementById(
        "currentDate"
    );


    if(element){

        element.innerHTML =
        date.toLocaleString();

    }


}


setInterval(
    displayDate,
    1000
);





// =====================================
// Simulated IoT Node Status
// =====================================


function checkNodeStatus(){


    let nodes =
    document.querySelectorAll(
        ".node-status"
    );



    nodes.forEach(function(node){


        let random =
        Math.random();


        if(random > 0.8){

            node.innerHTML =
            "Offline";


            node.className =
            "badge bg-danger";


        }
        else{


            node.innerHTML =
            "Online";


            node.className =
            "badge bg-success";


        }



    });


}


// refresh every 10 seconds

setInterval(
    checkNodeStatus,
    10000
);