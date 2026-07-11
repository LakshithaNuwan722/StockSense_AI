// backend-node/server.js
require('dotenv').config();
const express = require('express');
const cors = require('cors');
const axios = require('axios');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());
app.use(express.json());

// Health check
app.get('/health', (req, res) => {
    res.json({ status: 'ok', message: 'Node.js API is running' });
});

// Chat endpoint
app.post('/api/chat', async (req, res) => {
    try {
        const { query } = req.body;
        
        console.log(`[Node.js] Received query: ${query}`);
        
        const response = await axios.post(
            `${process.env.PYTHON_API}/orchestrate`,
            { query },
            { timeout: 30000 } // 30 seconds timeout
        );
        
        console.log(`[Node.js] Python response received`);
        res.json(response.data);
        
    } catch (error) {
        console.error('[Node.js] Error calling Python API:');
        console.error(error.message);
        
        if (error.response) {
            console.error('Python API Response:', error.response.data);
        }
        
        res.status(500).json({ 
            error: 'Failed to process request',
            status: 'error',
            details: error.message 
        });
    }
});

// Low stock endpoint
app.get('/api/inventory/low-stock', async (req, res) => {
    try {
        const response = await axios.get(`${process.env.PYTHON_API}/inventory/low-stock`);
        res.json(response.data);
    } catch (error) {
        console.error('Error fetching low stock:', error.message);
        res.status(500).json({ error: 'Failed to fetch low stock' });
    }
});

app.listen(PORT, () => {
    console.log(`Node.js API running on http://localhost:${PORT}`);
    console.log(`Python API URL: ${process.env.PYTHON_API}`);
});

// Webhook for stock update (simulating ERP system)
app.post('/api/webhooks/stock-update', async (req, res) => {
    try {
        const { productId, newStock } = req.body;

        if (!productId || newStock === undefined) {
            return res.status(400).json({ error: "productId and newStock are required" });
        }

        // Update stock in database via Python API
        await axios.post(`${process.env.PYTHON_API}/update-stock`, {
            productId,
            newStock
        });

        console.log(`[Webhook] Stock updated - Product ID: ${productId}, New Stock: ${newStock}`);
        
        res.json({ 
            status: "success", 
            message: "Stock updated successfully",
            productId, 
            newStock 
        });

    } catch (error) {
        console.error("[Webhook] Error:", error.message);
        res.status(500).json({ error: "Failed to update stock" });
    }
});