document.addEventListener("DOMContentLoaded", function () {


    const loginForm = document.getElementById("loginForm");


    if (!loginForm) {

        console.error("loginForm not found");

        return;

    }



    loginForm.addEventListener("submit", async function (event) {


        event.preventDefault();



        const email = document
            .getElementById("email")
            .value
            .trim();


        const password = document
            .getElementById("password")
            .value;



        try {



            const response = await fetch("/auth/login", {


                method: "POST",


                headers: {

                    "Content-Type": "application/json"

                },


                body: JSON.stringify({

                    email: email,

                    password: password

                })


            });




            const data = await response.json();



            console.log(data);




            if (response.ok) {



                // Save JWT Token

                localStorage.setItem(
                    "access_token",
                    data.access_token
                );



                // Success Toast

                showToast(
                    "Login Successful!",
                    "success"
                );



                setTimeout(() => {


                    window.location.href = "/dashboard";


                }, 2000);



            } 
            else {



                // Error Toast

                showToast(

                    data.detail || "Invalid Email or Password",

                    "error"

                );


            }



        } 
        
        catch (error) {



            console.error(error);



            showToast(

                "Unable to connect to the server.",

                "error"

            );



        }



    });



});