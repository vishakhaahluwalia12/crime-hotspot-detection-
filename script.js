
let map = L.map('map').setView([28.6,77.2],12);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

let lat, lon, heatLayer;

function getLocation(){
navigator.geolocation.getCurrentPosition(pos=>{
lat=pos.coords.latitude;
lon=pos.coords.longitude;
L.marker([lat,lon]).addTo(map);
map.setView([lat,lon],14);
});
}

function predict(){
if(!lat){alert("Click Locate first");return;}
fetch("http://127.0.0.1:5000/predict",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
latitude:lat,
longitude:lon,
hour:new Date().getHours(),
day:new Date().getDay()
})
})
.then(res=>res.json())
.then(data=>{
let r=document.getElementById("risk");
r.innerText=data.risk;
});
}

function toggleHeatmap(){
fetch("http://127.0.0.1:5000/data")
.then(res=>res.json())
.then(points=>{
if(heatLayer){
map.removeLayer(heatLayer);
heatLayer=null;
return;
}
heatLayer=L.heatLayer(points,{radius:25}).addTo(map);
});
}

function openDashboard(){
window.open("dashboard.html","_blank");
}
