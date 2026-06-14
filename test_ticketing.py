import unittest

from main import calculate_total_revenue


class TestTicketRevenue(
    unittest.TestCase
):

    def test_revenue_with_booked_and_cancelled(self):

        tickets = [
            {
                "price": 500.0,
                "status": "Booked"
            },
            {
                "price": 300.0,
                "status": "Cancelled"
            },
            {
                "price": 500.0,
                "status": "Booked"
            }
        ]

        self.assertEqual(
            calculate_total_revenue(
                tickets
            ),
            1000.0
        )

    def test_empty_ticket_list(self):

        self.assertEqual(
            calculate_total_revenue([]),
            0.0
        )


if __name__ == "__main__":
    unittest.main()