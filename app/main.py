from app.application.worker import Worker

if __name__ == "__main__":
    worker = Worker()
    worker.run()