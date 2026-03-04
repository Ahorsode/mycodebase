const express = require('express');
const sql = require('mssql');
const cors = require('cors');
const app = express();
const port = 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// MSSQL configuration
// MSSQL configuration
const dbConfig = {
    server: 'AHORSODE\\SQLEXPRESS',
    database: 'student_management',
    options: {
        trustedConnection: true,
        trustServerCertificate: true
    }
};
// Connect to MSSQL
// Connect to MSSQL
async function connectDB() {
    try {
        await sql.connect(dbConfig);
        console.log('Connected to MSSQL database');
    } catch (err) {
        console.error('Error connecting to MSSQL database:', err);
        process.exit(1);
    }
}
connectDB();

// API endpoints
// API endpoints
app.post('/api/students', async (req, res) => {
    const { student_name, email, phone, course } = req.body;
    
    try {
        const pool = await sql.connect(dbConfig);
        const result = await pool.request()
            .input('student_name', sql.NVarChar, student_name)
            .input('email', sql.NVarChar, email)
            .input('phone', sql.NVarChar, phone)
            .input('course', sql.NVarChar, course)
            .query('INSERT INTO students (student_name, email, phone, course) VALUES (@student_name, @email, @phone, @course)');
        
        res.json({ message: 'Student data saved successfully' });
    } catch (err) {
        console.error('Error saving student data:', err);
        res.status(500).json({ message: 'Error saving student data' });
    }
});
app.get('/api/students', async (req, res) => {
    try {
        const pool = await sql.connect(dbConfig);
        const result = await pool.request().query('SELECT * FROM students');
        res.json(result.recordset);
    } catch (err) {
        console.error('Error fetching student data:', err);
        res.status(500).json({ message: 'Error fetching student data' });
    }
});

// Start server
app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});