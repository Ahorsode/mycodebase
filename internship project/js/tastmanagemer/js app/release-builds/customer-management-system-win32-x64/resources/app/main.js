const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const mysql = require('mysql2/promise');

let mainWindow;
const dbConfig = {
  host: 'localhost',
  user: 'root',
  password: '',
  database: 'customer_db'
};

async function getConnection() {
  return await mysql.createConnection(dbConfig);
}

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

    const conn = await getConnection();
    const [existing] = await conn.execute(
      'SELECT id FROM customers WHERE email = ?',
      [customer.email]
    );

    if (existing.length > 0) {
      throw new Error('Email already exists');
    }

    const [result] = await conn.execute(
      'INSERT INTO customers (name, email, phone, address) VALUES (?, ?, ?, ?)',
      [customer.name, customer.email, customer.phone, customer.address]
    );

    await conn.end();
    return { success: true, id: result.insertId };
  } catch (error) {
    return { success: false, message: error.message };
  }
});

ipcMain.handle('search-customers', async (_, searchTerm = '') => {
  try {
    const conn = await getConnection();
    const [customers] = await conn.execute(
      'SELECT * FROM customers WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? OR address LIKE ?',
      [`%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`]
    );
    await conn.end();
    return { success: true, data: customers };
  } catch (error) {
    return { success: false, message: error.message };
  }
});

ipcMain.handle('delete-customer', async (_, id) => {
  try {
    const conn = await getConnection();
    await conn.execute('DELETE FROM customers WHERE id = ?', [id]);
    await conn.end();
    return { success: true };
  } catch (error) {
    return { success: false, message: error.message };
  }
});