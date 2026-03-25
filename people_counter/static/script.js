setInterval(()=>{

fetch('/count')
.then(res=>res.json())
.then(data=>{

document.getElementById("count").innerText = data.count

})

},1000)