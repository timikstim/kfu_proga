class Jar:
    def __init__(self):
        self.components = {}
        self.total_amount = 0

    def add(self, component, amount):
        if amount <= 0:
            raise ValueError("Количество должно быть положительным")

        if component in self.components:
            self.components[component] += amount
        else:
            self.components[component] = amount

        self.total_amount += amount

    def pour_out(self, amount):
        if amount <= 0:
            raise ValueError("Количество должно быть положительным")

        if amount > self.total_amount:
            raise ValueError("Недостаточно сока для выливания")

        components_copy = self.components.copy()

        for component, comp_amount in components_copy.items():
            ratio = comp_amount / self.total_amount
            removed = ratio * amount

            self.components[component] -= removed

            if self.components[component] <= 0:
                del self.components[component]

        self.total_amount -= amount

    def get_total_amount(self):
        return self.total_amount

    def get_concentrations(self):
        if self.total_amount == 0:
            return {}

        return {
            component: amount / self.total_amount
            for component, amount in self.components.items()
        }

    def __str__(self):
        return f"Jar(total={self.total_amount}, components={self.components})"
