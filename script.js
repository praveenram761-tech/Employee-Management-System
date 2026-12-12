const form = document.getElementById("employeeForm");
const message = document.getElementById("message");
const msg = document.getElementById("msg");



async function addEmployee(event) {
    event.preventDefault();

    const employee = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        department: document.getElementById("department").value,
        designation: document.getElementById("designation").value,
        date_of_joining: document.getElementById("date_of_joining").value,
        salary: Number(document.getElementById("salary").value),
        age: Number(document.getElementById("age").value)
    };

    try {
        const response = await fetch("http://127.0.0.1:8000/post/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(employee)
        });

        const result = await response.json();

        if (response.ok) {
            message.textContent = "Employee added successfully!";
            message.style.color = "green";
            form.reset();
        } else {
            message.textContent = JSON.stringify(result);
            message.style.color = "red";
            console.error(result);
        }
    } catch (error) {
        message.textContent = "Connection error: " + error.message;
        message.style.color = "red";
        console.error("Fetch error:", error);
    }
}

async function details(event) {
    event.preventDefault();
    try { const response = await fetch("http://127.0.0.1:8000/get/");
        if (!response.ok) { 
            throw new Error("HTTP error: " + response.status); 
        }
    const data = await response.json();
    const table=document.getElementById("employeeTable")
    table.innerHTML=""
    data.forEach(employee => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${employee.id ?? ""}</td>
            <td>${employee.name ?? ""}</td>
            <td>${employee.email ?? ""}</td>
            <td>${employee.department ?? ""}</td>
            <td>${employee.designation ?? ""}</td>
            <td>${employee.date_of_joining ?? ""}</td>
            <td>${employee.age ?? ""}</td>
            <td>${employee.salary ?? ""}</td>
            <td><button>Edit</button></td>
            <td><button>Delete</button></td>
         `;
        table.append(row);

    });
}catch(error) {
    msg.textContent="Error fetching employee data:" + error.message
    msg.style.color="red";
    console.error("Error fetching employee data:", error);
}
}