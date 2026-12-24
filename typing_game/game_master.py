#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Koki Goto
# SPDX-License-Identifier: BSD-3-Clause

import random
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class GameMaster(Node):

    def __init__(self):
        super().__init__('game_master')

        # 出題する単語
        self.words = [
            'robot',
            'python',
            'sensor',
            'camera',
            'ros2',
            'computer',
            'program',
            'keyboard',
            'software',
            'network'
        ]

        self.current_index = 0
        self.correct_count = 0

        # 問題を送信するPublisher
        self.word_pub = self.create_publisher(
            String, '/typing/word', 10
        )

        # 回答を受信するSubscriber
        self.answer_sub = self.create_subscription(
            String,
            '/typing/answer',
            self.check_answer,
            10
        )

        # プレイヤーの接続を待つ
        self.timer = self.create_timer(0.5, self.start_game)

        self.get_logger().info('Typing Game Ready!')

    def start_game(self):
        if self.word_pub.get_subscription_count() > 0:
            self.timer.cancel()
            random.shuffle(self.words)
            self.start_time = time.perf_counter()
            self.publish_word()

    def publish_word(self):
        msg = String()
        msg.data = self.words[self.current_index]
        self.word_pub.publish(msg)

        print(f'\n第{self.current_index + 1}問')
        print(f'お題：{msg.data}')

    def check_answer(self, msg):

        answer = msg.data.strip().lower()
        correct = self.words[self.current_index]

        if answer == correct:
            print('正解！')
            self.correct_count += 1
        else:
            print('不正解！')

        self.current_index += 1

        if self.current_index < len(self.words):
            self.publish_word()
        else:
            self.show_result()

    def show_result(self):

        total = len(self.words)
        rate = self.correct_count / total * 100
        end_time = time.perf_counter()
        elapsed_time = end_time - self.start_time



        print('\n========================')
        print('       結果発表')
        print('========================')
        print(f'問題数：{total}問')
        print(f'正解数：{self.correct_count}問')
        print(f'正解率：{rate:.1f}%')
        print(f'かかった時間：{elapsed_time:.1f}秒')
        print('ゲーム終了！')

        # ゲーム終了を通知
        msg = String()
        msg.data = 'GAME_OVER'
        self.word_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = GameMaster()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
             rclpy.shutdown()


if __name__ == '__main__':
    main()
