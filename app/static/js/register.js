document.addEventListener("DOMContentLoaded", function () {

    const registerForm = document.getElementById("registerForm");

    if (!registerForm) {
        console.error("Register form not found!");
        return;
    }

    registerForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        const username = document.getElementById("username").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value;
        const role = document.getElementById("role").value;

        const user = {
            username: username,
            email: email,
            password: password,
            role: role
        };

        console.log("Sending Data:", user);

        try {

            const response = await fetch("/auth/register", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(user)
            });

            const data = await response.json();

            console.log("Response:", data);

            if (response.ok) {

                    // SUCCESS TOAST

                showToast(
                    "Registration Successful!",
                    "success"
                );


                setTimeout(() => {

                    window.location.href = "/login";

                }, 2000);



            } 
            
            else {


                // ERROR TOAST

                showToast(
                    data.detail || "Registration Failed",
                    "error"
                );


            }



        } 
        
        catch (error) {


            console.error("Error:", error);


            showToast(
                "Unable to connect to the server.",
                "error"
            );


        }


    });


});