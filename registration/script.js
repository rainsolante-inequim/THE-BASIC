const password = document.getElementById("password");
const cp = document.getElementById("conpas");

const button = document.getElementById("submit");

const fi = document.getElementById("submit2");
const loginpas = document.getElementById("password2");


button.addEventListener("click", function() {
    let b = cp.value
    let a = password.value
    if (a === b){
        localStorage.setItem("password", a)
        window.location.href = "index2.html"
    } else{
        alert("do not match")
    }
} );


fi.addEventListener("click", function() {
    let c = loginpas.value
    let a = localStorage.getItem("password")
    if (a===c){
        window.location.href = "landing.html"
    } else {
        alert("wrong password")
    }
});

