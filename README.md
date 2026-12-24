# typing_game

## 説明

ROS 2を使用したタイピングゲームです。

ゲームマスターがお題となる英単語を出題し、プレイヤーがキーボードから回答します。回答が正しいかどうかを判定し、ゲーム終了後に正解数、正解率、かかった時間を表示します。

全10問のゲームです。
出題される英単語の順番はゲーム開始時にランダムに決まります。

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3

## 使用しているノード

### game_master

ゲーム全体を管理するノードです。

- 英単語のお題を出題する。
- プレイヤーから回答を受信する。
- 回答の正誤を判定する。
- 正解数と正解率を計算する。
- ゲームにかかった時間を計測する。
- ゲーム終了を通知する。

### typing_player

プレイヤーが操作するノードです。

- ゲームマスターからお題を受信する。
- キーボードから回答を入力する。
- 入力した回答をゲームマスターに送信する。

## トピック

| ノード | 通信 | トピック名 | メッセージ型 |
|---|---|---|---|
| game_master | Publish | /typing/word | std_msgs/msg/String |
| game_master | Subscribe | /typing/answer | std_msgs/msg/String |
| typing_player | Subscribe | /typing/word | std_msgs/msg/String |
| typing_player | Publish | /typing/answer | std_msgs/msg/String |

## 使い方

### 1. リポジトリをダウンロードする

GitHubからパッケージをダウンロードします。

```bash
$ cd ~/ros2_ws/src
$ git clone https://github.com/undake-man/typing_game.git
```

### 2. パッケージをビルドする

ダウンロードしたパッケージをビルドします。

```bash
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select typing_game
```

### 3. 環境を設定する

ROS 2からパッケージを実行できるようにします。

```bash
$ source ~/ros2_ws/install/setup.bash
```

### 4. ゲームマスターを起動する

1つ目のターミナルで実行します。

```bash
$ ros2 run typing_game game_master
```

### 5. プレイヤーを起動する

2つ目のターミナルで実行します。

```bash
$ cd ~/ros2_ws
$ source install/setup.bash
$ ros2 run typing_game typing_player
```

ゲームマスターとプレイヤーが接続するとゲームが始まります。

表示された英単語を入力してEnterキーを押してください。

## 結果表示

10問の回答が終わると、ゲームマスターに次の結果が表示されます。

- 問題数
- 正解数
- 正解率
- ゲームにかかった時間

### 表示例

```text
========================
       結果発表
========================
問題数：10問
正解数：9問
正解率：90.0%
かかった時間：35.2秒
ゲーム終了！
```

## ライセンス

このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。

© 2026 Koki Goto

## 生成AIの利用

プログラムの作成方法やエラーの解決方法について、生成AIを学習・相談に利用しました。
プログラムの動作確認と修正は自分で行いました。

