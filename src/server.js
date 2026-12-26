const http = require("node:http");

const port = Number.parseInt(process.env.PORT || "3000", 10);

const server = http.createServer((request, response) => {
  if (request.url === "/health") {
    response.writeHead(200, { "content-type": "application/json" });
    response.end(JSON.stringify({ status: "ok" }));
    return;
  }

  response.writeHead(404, { "content-type": "application/json" });
  response.end(JSON.stringify({ error: "Not found" }));
});

server.listen(port, "0.0.0.0", () => {
  console.log(`Server listening on port ${port}`);
});

// docker stop sends SIGTERM: stop accepting requests and let the current ones finish.
function shutdown() {
  server.close(() => process.exit(0));
  // Docker kills the container after 10 seconds, so do not wait longer than that.
  setTimeout(() => process.exit(1), 8000).unref();
}

process.once("SIGTERM", shutdown);
process.once("SIGINT", shutdown);
