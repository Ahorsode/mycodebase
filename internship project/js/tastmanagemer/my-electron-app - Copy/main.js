const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const mysql = require('mysql2/promise');

let mainWindow;

function createWindow() {
    mainWindow = new BrowserWindow({
        width: 900,
        height: 700,
        webPreferences: {
            nodeIntegration: true,
            contextIsolation: false
        }
    });

    mainWindow.loadFile('index.html');

    mainWindow.on('closed', function () {
        mainWindow = null;
    });
}

app.on('ready', createWindow);

app.on('window-all-closed', function () {
    if (process.platform !== 'darwin') app.quit();
});

app.on('activate', function () {
    if (mainWindow === null) createWindow();
});

// Database connection
async function getConnection() {
    return await mysql.createConnection({
        host: 'localhost',
        user: 'root',
        password: '',
        database: 'customer_db'
    });
}

// Save customer
ipcMain.handle('save-customer', async (_, data) => {
    try {
        const connection = await getConnection();
        // Check for duplicate email
        const [existing] = await connection.execute('SELECT COUNT(*) as count FROM customers WHERE email = ?', [data.email]);
        if (existing[0].count > 0) {
            await connection.end();
            return { success: false, message: 'Email already exists.' };
        }
        // Insert customer
        await connection.execute(
            'INSERT INTO customers (name, email, phone, address) VALUES (?, ?, ?, ?)',
            [data.name, data.email, data.phone, data.address]
        );
        await connection.end();
        return { success: true };
    } catch (error) {
        return { success: false, message: `Error: ${error.message}` };
    }
});

// Search customers
ipcMain.handle('search-customers', async (event, query) => {
    try {
        const connection = await getConnection();
        const [customers] = await connection.execute(
            'SELECT * FROM customers WHERE name LIKE ? OR email LIKE ? OR phone LIKE ?',
            [`%${query}%`, `%${query}%`, `%${query}%`]
        );
        await connection.end();
        return customers;
    } catch (error) {
        console.error('Search error:', error);
        return [];
    }
});