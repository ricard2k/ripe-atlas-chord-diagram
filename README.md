# RIPE Atlas Chord Diagram

This project queries the RIPE Atlas Measurements API for existing traceroutes to a specified IP address and generates a chord diagram illustrating the relationship between the requesting Autonomous System (AS) and the responding AS.

## Project Structure

```
ripe-atlas-chord-diagram
├── src
│   ├── main.py          # Entry point of the application
│   ├── api
│   │   └── ripe_atlas.py # Functions to interact with the RIPE Atlas Measurements API
│   ├── diagrams
│   │   └── chord_diagram.py # Functions to create a chord diagram
│   ├── utils
│   │   └── as_lookup.py # Utility functions for looking up Autonomous Systems
│   └── config.py       # Configuration settings for the project
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ripe-atlas-chord-diagram
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python src/main.py
   ```

2. Enter the IP address when prompted. The application will query the RIPE Atlas Measurements API for traceroutes and generate a chord diagram.

## Modules

- **main.py**: Handles user input and orchestrates the querying of the RIPE Atlas API and the generation of the chord diagram.
- **ripe_atlas.py**: Contains functions to interact with the RIPE Atlas Measurements API, including retrieving traceroutes.
- **chord_diagram.py**: Contains functions to create a chord diagram based on the relationships between ASes.
- **as_lookup.py**: Provides utility functions for looking up Autonomous Systems based on IP addresses.
- **config.py**: Stores configuration settings such as API endpoints and keys.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.