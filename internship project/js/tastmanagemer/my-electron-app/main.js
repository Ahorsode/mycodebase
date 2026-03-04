const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const Database = require('better-sqlite3');

let mainWindow;
let db;

function createWindow() {
    mainWindow = new BrowserWindow({
        width: 900,
        height: 700,
        webPreferences: {
            nodeIntegration: false,
            contextIsolation: true,
            preload: path.join(__dirname, 'preload.js')
        }
    });

    mainWindow.loadFile('index.html');

    mainWindow.on('closed', () => {
        mainWindow = null;
    });
}

app.whenReady().then(() => {
    // Initialize SQLite database
    db = new Database(path.join(__dirname, 'customer_db.sqlite'));
    // Create customers table if it doesn't exist
    db.exec(`
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            address TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    `);
    createWindow();

    app.on('activate', () => {
        if (BrowserWindow.getAllWindows().length === 0) {
            createWindow();
        }
    });
});

app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') {
        app.quit();
    }
});

ipcMain.handle('save-customer', async (_, customer) => {
    try {
        if (!customer.name || !customer.email) {
            throw new Error('Name and email are required');
        }

        // Check for duplicate email
        const existing = db.prepare('SELECT id FROM customers WHERE email = ?').get(customer.email);
        if (existing) {
            throw new Error('Email already exists');
        }

        // Insert customer
        const result = db.prepare(
            'INSERT INTO customers (name, email, phone, address) VALUES (?, ?, ?, ?)'
        ).run(customer.name, customer.email, customer.phone, customer.address);

        return { success: true, id: result.lastInsertRowid };
    } catch (error) {
        return { success: false, message: error.message };
    }
});

ipcMain.handle('search-customers', async (_, searchTerm = '') => {
    try {
        const customers = db.prepare(
            'SELECT * FROM customers WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? OR address LIKE ?'
        ).all(`%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`);
        return { success: true, data: customers };
    } catch (error) {
        return { success: false, message: error.message };
    }
});

ipcMain.handle('delete-customer', async (_, id) => {
    try {
        db.prepare('DELETE FROM customers WHERE id = ?').run(id);
        return { success: true };
    } catch (error) {
        return { success: false, message: error.message };
    }
});

app.on('will-quit', () => {
    // Close database connection
    db.close();
});