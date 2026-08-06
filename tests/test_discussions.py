"""Unit tests for DiscussionManager posts and comments."""

import unittest
from src.community.discussion_manager import DiscussionManager


class TestDiscussions(unittest.TestCase):
    """Test suite covering community discussion posts and comments."""

    def test_post_creation_and_commenting(self):
        """Tests post creation, liking, and adding comments."""
        manager = DiscussionManager()
        post = manager.create_post(
            community_id="C1",
            author_id="U1",
            title="Who is strongest Avenger?",
            content="Discuss below!",
        )
        self.assertEqual(post.title, "Who is strongest Avenger?")

        liked = manager.like_post(post.post_id, "U2")
        self.assertTrue(liked)

        comment = manager.add_comment(
            post_id=post.post_id,
            author_id="U2",
            content="Thor obviously!",
        )
        self.assertEqual(comment.content, "Thor obviously!")

        comments = manager.get_post_comments(post.post_id)
        self.assertEqual(len(comments), 1)


if __name__ == "__main__":
    unittest.main()
