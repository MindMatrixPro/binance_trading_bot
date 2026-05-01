import logging
import os

# Make sure the logs folder exists before writing to it
os.makedirs("logs", exist_ok=True)

def setup_logger():
    # Log format: timestamp, level, and the actual message
    log_format = "%(asctime)s [%(levelname)s] %(message)s"

    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            # Save logs to file for record keeping
            logging.FileHandler("logs/trading_bot.log"),
            # Also print to terminal so we can see live
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logger()