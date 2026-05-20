const express = require('express');
const path = require('path');

const app = express();
const PORT = 3000;

// Yêu cầu Express phục vụ các file tĩnh trong cùng thư mục
app.use(express.static(path.join(__dirname, 'public')));
app.use('/js', express.static(path.join(__dirname, 'js')));
app.use('/css', express.static(path.join(__dirname, 'css')));

// Mặc định trả về file index.html
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(PORT, () => {
    console.log(`🚀 Client Web đang chạy tại: http://localhost:${PORT}`);
});