from app import app
from components.layout import create_layout

# Import callbacks AFTER app is created
import callbacks.allocation
import callbacks.results
import callbacks.time_controls

# Set layout
app.layout = create_layout()

# Run server
if __name__ == "__main__":
    app.run(debug=True)
