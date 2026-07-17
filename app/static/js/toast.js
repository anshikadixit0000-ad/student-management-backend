function showToast(message, type="success"){


    const container = document.getElementById("toast-container");


    const toast = document.createElement("div");



    let icon = "bi-check-circle-fill";


    if(type === "error"){

        icon = "bi-x-circle-fill";

    }


    else if(type === "warning"){

        icon = "bi-exclamation-circle-fill";

    }



    toast.className = `toast ${type}`;



    toast.innerHTML = `

        <div class="toast-icon">

            <i class="bi ${icon}"></i>

        </div>


        <div class="toast-message">

            ${message}

        </div>

    `;



    container.appendChild(toast);



    setTimeout(()=>{


        toast.style.animation = "slideOut .4s";


        setTimeout(()=>{

            toast.remove();

        },400);


    },3000);


}