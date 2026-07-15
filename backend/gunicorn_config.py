# Gunicorn configuration file

# Bind to this address and port
bind = "0.0.0.0:5000"

# Number of workers (recommended: 2*CPU + 1)
workers = 6

# Number of threads per worker
threads = 2

# Worker class - using sync for simplicity
worker_class = "sync"

# Timeout for requests
timeout = 120

# Keep-alive timeout
keepalive = 5

# Logging
accesslog = "-"
errorlog = "-"
loglevel = "info"

# Preload the application before workers are forked
preload_app = True
