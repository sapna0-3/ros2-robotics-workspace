
import rclpy

from rclpy.node import Node
from rclpy.action import ActionClient
from action_msgs.msg import GoalStatus

from my_first_interfaces.action import Fibonacci


class FibonacciActionClient(Node):

    def __init__(self):
        super().__init__('fibonacci_action_client')

        self.feedback_count = 0
        self._goal_handle = None

        self._action_client = ActionClient(
            self,
            Fibonacci,
            'fibonacci'
        )

    def send_goal(self, order):

        self._action_client.wait_for_server()

        goal_msg = Fibonacci.Goal()
        goal_msg.order = order

        self.get_logger().info(f'Sending goal: {order}')

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )

        self._send_goal_future.add_done_callback(
            self.goal_response_callback
        )

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected!')
            return

        self.get_logger().info('Goal accepted!')

        self._goal_handle = goal_handle

        self._get_result_future = goal_handle.get_result_async()

        self._get_result_future.add_done_callback(
            self.get_result_callback
        )

    def feedback_callback(self, feedback_msg):

        feedback = feedback_msg.feedback

        self.feedback_count += 1

        self.get_logger().info(
            f'Received feedback: {list(feedback.partial_sequence)}'
        )

        if self.feedback_count == 2:

            self.get_logger().info('Requesting goal cancellation!')

            self._cancel_future = self._goal_handle.cancel_goal_async()

            self._cancel_future.add_done_callback(
                self.cancel_done_callback
            )

    def cancel_done_callback(self, future):

        cancel_response = future.result()

        if len(cancel_response.goals_canceling) > 0:
            self.get_logger().info('Cancellation accepted by server!')
        else:
            self.get_logger().info('Cancellation rejected!')

    def get_result_callback(self, future):

        wrapped_result = future.result()
        result = wrapped_result.result

        if wrapped_result.status == GoalStatus.STATUS_CANCELED:

            self.get_logger().info(
                f'Goal cancelled! Partial sequence: {list(result.sequence)}'
            )

        elif wrapped_result.status == GoalStatus.STATUS_SUCCEEDED:

            self.get_logger().info(
                f'Goal completed! Final sequence: {list(result.sequence)}'
            )

        else:
            self.get_logger().info(
                f'Goal ended with status: {wrapped_result.status}'
            )


def main(args=None):

    rclpy.init(args=args)

    action_client = FibonacciActionClient()

    action_client.send_goal(5)

    try:
        rclpy.spin(action_client)
    finally:
        action_client.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
