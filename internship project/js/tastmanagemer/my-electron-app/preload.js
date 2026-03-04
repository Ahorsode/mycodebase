const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
    saveCustomer: (customer) => ipcRenderer.invoke('save-customer', customer),
    searchCustomers: (searchTerm) => ipcRenderer.invoke('search-customers', searchTerm),
    deleteCustomer: (id) => ipcRenderer.invoke('delete-customer', id)
});