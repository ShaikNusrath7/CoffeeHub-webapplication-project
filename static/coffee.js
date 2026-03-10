 let btn=document.getElementById("button");
    btn.addEventListener("click",
function validate(event){
    event.preventDefault();
    let name= document.getElementById("naam").value .trim();
    let email=document.getElementById("mail").value .trim();
    let pass=document.getElementById("msg").value .trim();
    if(name===""){
        alert("Name is required")
        return false;
    }
    if(email===""){
        alert("Email is required")
        return false;
    }
    if(pass===""){
        alert("Message is required")
        return false;
    }

    alert("Submit Successively")
    return true;
}
 )