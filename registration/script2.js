const fi = document.getElementById("submit2");
const loginpas = document.getElementById("password2");

fi.addEventListener("click", function() {
    let c = loginpas.value
    let a = localStorage.getItem("password")
    if (a===c){
        window.location.href = "landing.html"
    } else {
        alert("wrong password")
    }
});