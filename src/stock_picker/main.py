#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime
from pydantic.warnings import PydanticDeprecatedSince20, PydanticDeprecatedSince211
from stock_picker.crew import StockPicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
warnings.filterwarnings("ignore", category=PydanticDeprecatedSince20)
warnings.filterwarnings("ignore", category=PydanticDeprecatedSince211)


def run():
    """
    Run the research crew.
    """
    inputs = {
        'sector': 'Rating Agencies',
        "current_date": str(datetime.now())
    }

    # Create and run the crew
    result = StockPicker().crew().kickoff(inputs=inputs)

    # Print the result
    print("\n\n=== FINAL DECISION ===\n\n")
    print(result.raw)


if __name__ == "__main__":
    run()