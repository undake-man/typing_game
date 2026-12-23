#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Koki Goto
# SPDX-License-Identifier: BSD-3-Clause

import threading

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class TypingPlayer(Node):

    def __init__(self):
        super().__init__('typing_player')

        self.current_word = None
        self.game_over = False

        # 回答を送信するPublisher
        self.answer_pub = self.create_publisher(
            String, '/typing/answer', 10
        )

        # お題を受信するSubscriber
        self.word_sub = self.create_subscription(
            String,
            '/typing/word',
            self.receive_word,
            10
        )

        self.input_thread = threading.Thread(
            target=self.input_loop,
            daemon=True
        )
        self.input_thread.start()

    def receive_word(self, msg):

        if msg.data == 'GAME_OVER':
            self.game_over = True
            print('\nゲームが終了しました。')
            return

        self.current_word = msg.data
        print(f'\n入力してください：{self.current_word}')

    def input_loop(self):

        while rclpy.ok() and not self.game_over:

            if self.current_word is None:
                continue

            answer = input('> ')

            if self.game_over:
                break

            msg = String()
            msg.data = answer

            self.answer_pub.publish(msg)
            self.current_word = None


def main(args=None):

    rclpy.init(args=args)

    node = TypingPlayer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
