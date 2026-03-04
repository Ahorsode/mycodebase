const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const sqlite3 = require('sqlite3').verbose();
const bcrypt = require('bcrypt');

let mainWindow;
let db;

function initDatabase() {
  return new Promise((resolve, reject) => {
    const dbPath = path.join(__dirname, 'customer_db.sqlite');
    db = new sqlite3.Database(dbPath, (err) => {
      if (err) {
        reject(err);
        return;
      }
      
      db.run(`
        CREATE TABLE IF NOT EXISTS customers (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          name TEXT NOT NULL,
          email TEXT NOT NULL UNIQUE,
          phone TEXT,
          address TEXT,
          created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
      `);
      db.run(`
        CREATE TABLE IF NOT EXISTS users (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT NOT NULL UNIQUE,
          password TEXT NOT NULL,
          created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
      `, async (err) => {
        if (err) {
          reject(err);
          return;
        }
        
        try {
          const defaultAdmin = {
            username: 'admin',
            password: await bcrypt.hash('admin123', 10) 
          };
          db.run(
            'INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)',
            [defaultAdmin.username, defaultAdmin.password],
            (err) => {
              if (err) {
                reject(err);
                return;
              }
              resolve();
            }
          );
        } catch (error) {
          reject(error);
        }
      });
    });
  });
}

function createLoginWindow() {
  mainWindow = new BrowserWindow({
    width: 500,
    height: 600,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      preload: path.join(__dirname, 'preload.js')
    }
  });

  mainWindow.loadFile('login.html');
  mainWindow.setMenuBarVisibility(false);


  mainWindow.on('closed', () => {
    mainWindow = null;
  });
}

function createMainWindow() {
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
  mainWindow.setMenuBarVisibility(false);
 

  mainWindow.on('closed', () => {
    mainWindow = null;
  });
}

app.whenReady().then(async () => {
  try {
    await initDatabase();
    createLoginWindow();

    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) {
        createLoginWindow();
      }
    });
  } catch (error) {
    console.error('Failed to initialize database:', error);
    app.quit();
  }
});

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    if (db) {
      db.close((err) => {
        if (err) {
          console.error('Error closing database:', err);
        }
        app.quit();
      });
    } else {
      app.quit();
    }
  }
});

ipcMain.handle('login', async (_, { username, password }) => {
  try {
    return new Promise((resolve, reject) => {
      db.get('SELECT * FROM users WHERE username = ?', [username], async (err, row) => {
        if (err) {
          reject({ success: false, message: err.message });
          return;
        }
        if (!row) {
          reject({ success: false, message: 'Invalid username or password' });
          return;
        }
        const match = await bcrypt.compare(password, row.password);
        if (match) {
          if (mainWindow) {
            mainWindow.close();
          }
          createMainWindow();

          resolve({ success: true });
        } else {
          reject({ success: false, message: 'Invalid username or password' });
        }
      });
    });
  } catch (error) {
    return { success: false, message: error.message };
  }
});

ipcMain.handle('save-customer', async (_, customer) => {
  try {
    if (!customer.name || !customer.email) {
      throw new Error('Name and email are required');
    }

    return new Promise((resolve, reject) => {
      db.get('SELECT id FROM customers WHERE email = ?', [customer.email], (err, row) => {
        if (err) {
          reject({ success: false, message: err.message });
          return;
        }
        if (row) {
          reject({ success: false, message: 'Email already exists' });
          return;
        }

        db.run(
          'INSERT INTO customers (name, email, phone, address) VALUES (?, ?, ?, ?)',
          [customer.name, customer.email, customer.phone, customer.address],
          function(err) {
            if (err) {
              reject({ success: false, message: err.message });
              return;
            }
            resolve({ success: true, id: this.lastID });
          }
        );
      });
    });
  } catch (error) {
    return { success: false, message: error.message };
  }
});

ipcMain.handle('search-customers', async (_, searchTerm = '') => {
  try {
    return new Promise((resolve, reject) => {
      db.all(
        'SELECT * FROM customers WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? OR address LIKE ?',
        [`%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`, `%${searchTerm}%`],
        (err, rows) => {
          if (err) {
            reject({ success: false, message: err.message });
            return;
          }
          resolve({ success: true, data: rows });
        }
      );
    });
  } catch (error) {
    return { success: false, message: error.message };
  }
});

ipcMain.handle('delete-customer', async (_, id) => {
  try {
    return new Promise((resolve, reject) => {
      db.run('DELETE FROM customers WHERE id = ?', [id], (err) => {
        if (err) {
          reject({ success: false, message: err.message });
          return;
        }
        resolve({ success: true });
      });
    });
  } catch (error) {
    return { success: false, message: error.message };
  }
});