
import rclpy
import time

from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor

from my_first_interfaces.action import Fibonacci


class FibonacciActionServer(Node):

    def __init__(self):
        super().__init__('fibonacci_action_server')

        self.callback_group = ReentrantCallbackGroup()

        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            self.execute_callback,
            cancel_callback=self.cancel_callback,
            callback_group=self.callback_group
        )

        self.get_logger().info('Fibonacci action server is ready!')

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Cancellation request received!')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):

        self.get_logger().info('Executing Fibonacci goal...')

        order = goal_handle.request.order
        sequence = []

        for i in range(order):

            if goal_handle.is_cancel_requested:

                self.get_logger().info('Goal cancellation requested!')

                goal_handle.canceled()

                result = Fibonacci.Result()
                result.sequence = sequence
                return result

            if i == 0:
                sequence.append(0)
            elif i == 1:
                sequence.append(1)
            else:
                sequence.append(sequence[i - 1] + sequence[i - 2])

            feedback_msg = Fibonacci.Feedback()
            feedback_msg.partial_sequence = sequence
            goal_handle.publish_feedback(feedback_msg)

            self.get_logger().info(f'Feedback: {sequence}')

            time.sleep(1)

        goal_handle.succeed()

        result = Fibonacci.Result()
        result.sequence = sequence

        self.get_logger().info(f'Final result: {sequence}')

        return result


def main(args=None):

    rclpy.init(args=args)

    action_server = FibonacciActionServer()
    executor = MultiThreadedExecutor(num_threads=2)

    executor.add_node(action_server)

    try:
        executor.spin()
    finally:
        executor.shutdown()
        action_server.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
