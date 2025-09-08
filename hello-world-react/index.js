const express = require('express');
const path = require('path');
const app = express();

app.use(express.static(path.join(__dirname, '/hello-react/build')));

//app.use((req, res) => {
//    res.status(200).send('Hello, world!');
//});
// Start the server
const PORT = process.env.CDSW_APP_PORT;
const HOST = "127.0.0.1";
app.listen(PORT, HOST, () => {
    console.log(`App listening on port ${HOST}:${PORT}`);
});


