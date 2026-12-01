class CalculationHistory:
    def __init__(self):
        # Stored newest-first so the UI can prepend without extra work
        self.items = []

    def add(self, expression, result):
        # Insert at index 0 so most recent entries appear at the top
        self.items.insert(0, (expression, result))

    def clear(self):
        self.items.clear()