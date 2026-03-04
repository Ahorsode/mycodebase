<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hospital Management System - MIS</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Custom CSS -->
    <link rel="stylesheet" href="css/styles.css">
</head>
<body class="bg-gray-100 font-sans">
    <div class="flex h-screen">
        <!-- Sidebar -->
        <div class="w-64 bg-blue-800 text-white p-6">
            <h1 class="text-2xl font-bold mb-8">HMS - MIS</h1>
            <ul>
                <li class="mb-4"><button onclick="showSection('dashboard')" class="w-full text-left p-2 rounded hover:bg-blue-700">Dashboard</button></li>
                <li class="mb-4"><button onclick="showSection('departments')" class="w-full text-left p-2 rounded hover:bg-blue-700">Departments</button></li>
                <li class="mb-4"><button onclick="showSection('doctors')" class="w-full text-left p-2 rounded hover:bg-blue-700">Doctors</button></li>
                <li class="mb-4"><button onclick="showSection('patients')" class="w-full text-left p-2 rounded hover:bg-blue-700">Patients</button></li>
                <li class="mb-4"><button onclick="showSection('appointments')" class="w-full text-left p-2 rounded hover:bg-blue-700">Appointments</button></li>
                <li class="mb-4"><button onclick="showSection('medical_records')" class="w-full text-left p-2 rounded hover:bg-blue-700">Medical Records</button></li>
                <li class="mb-4"><button onclick="showSection('billing')" class="w-full text-left p-2 rounded hover:bg-blue-700">Billing</button></li>
                <li class="mb-4"><button onclick="showSection('inventory')" class="w-full text-left p-2 rounded hover:bg-blue-700">Inventory</button></li>
                <li class="mb-4"><button onclick="showSection('staff')" class="w-full text-left p-2 rounded hover:bg-blue-700">Staff</button></li>
                <li class="mb-4"><button onclick="showSection('rooms')" class="w-full text-left p-2 rounded hover:bg-blue-700">Rooms</button></li>
                <li class="mb-4"><button onclick="showSection('admissions')" class="w-full text-left p-2 rounded hover:bg-blue-700">Admissions</button></li>
            </ul>
        </div>

        <!-- Main Content -->
        <div class="flex-1 p-8 overflow-auto">
            <!-- Dashboard Section -->
            <div id="dashboard" class="section">
                <h2 class="text-3xl font-bold mb-6">Dashboard</h2>
                <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div class="bg-white p-6 rounded-lg shadow"><h3 class="text-xl font-semibold">Total Patients</h3><p id="total-patients" class="text-3xl mt-2">0</p></div>
                    <div class="bg-white p-6 rounded-lg shadow"><h3 class="text-xl font-semibold">Appointments Today</h3><p id="appointments-today" class="text-3xl mt-2">0</p></div>
                    <div class="bg-white p-6 rounded-lg shadow"><h3 class="text-xl font-semibold">Low Inventory Items</h3><p id="low-inventory" class="text-3xl mt-2">0</p></div>
                    <div class="bg-white p-6 rounded-lg shadow"><h3 class="text-xl font-semibold">Active Admissions</h3><p id="active-admissions" class="text-3xl mt-2">0</p></div>
                    <div class="bg-white p-6 rounded-lg shadow"><h3 class="text-xl font-semibold">Available Rooms</h3><p id="available-rooms" class="text-3xl mt-2">0</p></div>
                </div>
            </div>

            <!-- Departments Section -->
            <div id="departments" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Department Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Department List</h3>
                    <table class="w-full border-collapse" id="department-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Name</th>
                                <th class="border p-2">Head Doctor</th>
                                <th class="border p-2">Description</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Doctors Section -->
            <div id="doctors" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Doctor Management</h2>
                <div class="bg-white p-6 rounded-lg shadow mb-6">
                    <h3 class="text-xl font-semibold mb-4">Add New Doctor</h3>
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <input type="text" id="doctor-first-name" placeholder="First Name" class="border p-2 rounded">
                        <input type="text" id="doctor-last-name" placeholder="Last Name" class="border p-2 rounded">
                        <input type="email" id="doctor-email" placeholder="Email" class="border p-2 rounded">
                        <input type="text" id="doctor-phone" placeholder="Phone" class="border p-2 rounded">
                        <input type="text" id="doctor-specialty" placeholder="Specialty" class="border p-2 rounded">
                        <select id="doctor-department" class="border p-2 rounded">
                            <option value="">Select Department</option>
                        </select>
                    </div>
                    <button onclick="addDoctor()" class="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Add Doctor</button>
                </div>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Doctor List</h3>
                    <table class="w-full border-collapse" id="doctor-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Name</th>
                                <th class="border p-2">Specialty</th>
                                <th class="border p-2">Department</th>
                                <th class="border p-2">Email</th>
                                <th class="border p-2">Phone</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Patients Section -->
            <div id="patients" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Patient Management</h2>
                <div class="bg-white p-6 rounded-lg shadow mb-6">
                    <h3 class="text-xl font-semibold mb-4">Add New Patient</h3>
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <input type="text" id="patient-first-name" placeholder="First Name" class="border p-2 rounded">
                        <input type="text" id="patient-last-name" placeholder="Last Name" class="border p-2 rounded">
                        <input type="date" id="patient-dob" placeholder="Date of Birth" class="border p-2 rounded">
                        <select id="patient-gender" class="border p-2 rounded">
                            <option value="Male">Male</option>
                            <option value="Female">Female</option>
                            <option value="Other">Other</option>
                        </select>
                        <input type="email" id="patient-email" placeholder="Email" class="border p-2 rounded">
                        <input type="text" id="patient-phone" placeholder="Phone" class="border p-2 rounded">
                        <input type="text" id="patient-address" placeholder="Address" class="border p-2 rounded">
                        <select id="patient-blood-group" class="border p-2 rounded">
                            <option value="A+">A+</option>
                            <option value="A-">A-</option>
                            <option value="B+">B+</option>
                            <option value="B-">B-</option>
                            <option value="AB+">AB+</option>
                            <option value="AB-">AB-</option>
                            <option value="O+">O+</option>
                            <option value="O-">O-</option>
                        </select>
                        <input type="text" id="patient-emergency-contact" placeholder="Emergency Contact" class="border p-2 rounded">
                    </div>
                    <button onclick="addPatient()" class="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Add Patient</button>
                </div>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Patient List</h3>
                    <table class="w-full border-collapse" id="patient-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Name</th>
                                <th class="border p-2">DOB</th>
                                <th class="border p-2">Gender</th>
                                <th class="border p-2">Email</th>
                                <th class="border p-2">Phone</th>
                                <th class="border p-2">Blood Group</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Appointments Section -->
            <div id="appointments" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Appointment Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Appointment List</h3>
                    <table class="w-full border-collapse" id="appointment-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Patient</th>
                                <th class="border p-2">Doctor</th>
                                <th class="border p-2">Department</th>
                                <th class="border p-2">Date</th>
                                <th class="border p-2">Status</th>
                                <th class="border p-2">Reason</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Medical Records Section -->
            <div id="medical_records" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Medical Records</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Medical Records List</h3>
                    <table class="w-full border-collapse" id="medical-record-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Patient</th>
                                <th class="border p-2">Doctor</th>
                                <th class="border p-2">Visit Date</th>
                                <th class="border p-2">Diagnosis</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Billing Section -->
            <div id="billing" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Billing Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Billing List</h3>
                    <table class="w-full border-collapse" id="billing-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Patient</th>
                                <th class="border p-2">Amount</th>
                                <th class="border p-2">Payment Status</th>
                                <th class="border p-2">Bill Date</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Inventory Section -->
            <div id="inventory" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Inventory Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Inventory List</h3>
                    <table class="w-full border-collapse" id="inventory-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Name</th>
                                <th class="border p-2">Type</th>
                                <th class="border p-2">Quantity</th>
                                <th class="border p-2">Unit Price</th>
                                <th class="border p-2">Expiry Date</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Staff Section -->
            <div id="staff" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Staff Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Staff List</h3>
                    <table class="w-full border-collapse" id="staff-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Name</th>
                                <th class="border p-2">Role</th>
                                <th class="border p-2">Email</th>
                                <th class="border p-2">Phone</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Rooms Section -->
            <div id="rooms" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Room Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Room List</h3>
                    <table class="w-full border-collapse" id="room-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Room Number</th>
                                <th class="border p-2">Type</th>
                                <th class="border p-2">Department</th>
                                <th class="border p-2">Status</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- Admissions Section -->
            <div id="admissions" class="section hidden">
                <h2 class="text-3xl font-bold mb-6">Admission Management</h2>
                <div class="bg-white p-6 rounded-lg shadow">
                    <h3 class="text-xl font-semibold mb-4">Admission List</h3>
                    <table class="w-full border-collapse" id="admission-table">
                        <thead>
                            <tr class="bg-gray-200">
                                <th class="border p-2">ID</th>
                                <th class="border p-2">Patient</th>
                                <th class="border p-2">Room</th>
                                <th class="border p-2">Doctor</th>
                                <th class="border p-2">Admission Date</th>
                                <th class="border p-2">Discharge Date</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <!-- JavaScript -->
    <script src="js/script.js"></script>
</body>
</html>