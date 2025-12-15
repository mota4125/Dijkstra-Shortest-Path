import unittest
from math import inf
from F_graph_data.shortest_path import dijkstra, graph_video, graph_small


class TestShortestPath(unittest.TestCase):

    def test_video_graph_shortest_path(self):
        path, dist, distances, preds = dijkstra(graph_video, 'S', 'E')
        self.assertEqual(path, ['S', 'B', 'H', 'G', 'E'])
        self.assertEqual(dist, 7)

    def test_small_graph_shortest_path(self):
        path, dist, distances, preds = dijkstra(graph_small, 'A', 'C')
        self.assertEqual(path, ['A', 'B', 'D', 'F', 'C'])
        self.assertEqual(dist, 12)

    def test_no_path(self):
        tiny = {'X': {}, 'Y': {}}
        path, dist, distances, preds = dijkstra(tiny, 'X', 'Y')
        self.assertEqual(path, [])
        self.assertEqual(dist, float('inf'))

    def test_start_equals_end(self):
        path, dist, distances, preds = dijkstra(graph_small, 'A', 'A')
        self.assertEqual(path, ['A'])
        self.assertEqual(dist, 0)


if __name__ == '__main__':
    unittest.main()
