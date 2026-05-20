document.getElementById('loanForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Gói 7 biến dữ liệu
    const payload = {
        loan_amnt: parseFloat(document.getElementById('loan_amnt').value),
        annual_inc: parseFloat(document.getElementById('annual_inc').value),
        dti: parseFloat(document.getElementById('dti').value),
        installment: parseFloat(document.getElementById('installment').value),
        int_rate: parseFloat(document.getElementById('int_rate').value),
        emp_length: parseFloat(document.getElementById('emp_length').value),
        revol_util: parseFloat(document.getElementById('revol_util').value)
    };

    const resultBox = document.getElementById('resultBox');
    resultBox.className = "mt-8 p-5 rounded-lg text-center text-lg border-2 border-gray-300 text-gray-700 font-semibold";
    resultBox.innerHTML = 'Hệ thống AI đang phân tích dữ liệu...';
    resultBox.classList.remove('hidden');

    try {
        const response = await fetch('http://localhost:8000/api/v1/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        
        const data = await response.json();
        
        // Hiển thị màu sắc dựa vào nhãn 1 (Rủi ro) hoặc 0 (An toàn)
        if (data.prediction_code === 1) {
            resultBox.className = "mt-8 p-5 rounded-lg text-center text-lg border-2 border-red-500 bg-red-50 text-red-700";
        } else {
            resultBox.className = "mt-8 p-5 rounded-lg text-center text-lg border-2 border-green-500 bg-green-50 text-green-700";
        }
        
        resultBox.innerHTML = `
            <strong>KẾT QUẢ ĐÁNH GIÁ:</strong> ${data.risk_status} <br><br>
            <strong>Xác suất vỡ nợ:</strong> <span class="text-2xl">${data.bad_debt_probability_percent}%</span> <br><br>
            <strong>Khuyến nghị hệ thống:</strong> ${data.advice}
        `;
        
    } catch (error) {
        resultBox.className = "mt-8 p-5 rounded-lg text-center text-lg border-2 border-red-500 bg-red-50 text-red-700";
        resultBox.innerHTML = 'Lỗi mất kết nối tới Máy chủ AI ở Backend!';
    }
});