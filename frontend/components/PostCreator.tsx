'use client';

import { useState } from 'react';
import { postsAPI } from '@/lib/api';

export default function PostCreator() {
  const [content, setContent] = useState('');
  const [topic, setTopic] = useState('');
  const [loading, setLoading] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [scheduledAt, setScheduledAt] = useState('');

  const handleGenerateContent = async () => {
    if (!topic.trim()) return;
    
    setGenerating(true);
    try {
      const response = await postsAPI.generateContent(topic);
      setContent(response.data.content);
    } catch (error) {
      console.error('Error generating content:', error);
      alert('Failed to generate content. Please try again.');
    } finally {
      setGenerating(false);
    }
  };

  const handleCreatePost = async () => {
    if (!content.trim()) return;
    
    setLoading(true);
    try {
      const postData = {
        content_text: content,
        scheduled_at: scheduledAt || undefined,
      };
      
      await postsAPI.createPost(postData);
      setContent('');
      setTopic('');
      setScheduledAt('');
      
      // Trigger a refresh of the post list
      window.location.reload();
    } catch (error) {
      console.error('Error creating post:', error);
      alert('Failed to create post. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-lg font-medium text-gray-900 mb-4">Create New Post</h2>
      
      <div className="space-y-4">
        {/* AI Content Generation */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Generate AI Content
          </label>
          <div className="flex gap-2">
            <input
              type="text"
              placeholder="Enter a topic..."
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
            />
            <button
              onClick={handleGenerateContent}
              disabled={generating || !topic.trim()}
              className="px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 disabled:opacity-50"
            >
              {generating ? 'Generating...' : 'Generate'}
            </button>
          </div>
        </div>

        {/* Content Textarea */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Content
          </label>
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            placeholder="Write your post content here..."
            rows={4}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
          />
        </div>

        {/* Schedule */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Schedule (Optional)
          </label>
          <input
            type="datetime-local"
            value={scheduledAt}
            onChange={(e) => setScheduledAt(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
          />
        </div>

        {/* Create Button */}
        <button
          onClick={handleCreatePost}
          disabled={loading || !content.trim()}
          className="w-full py-2 px-4 bg-green-600 text-white rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500 disabled:opacity-50"
        >
          {loading ? 'Creating...' : 'Create Post'}
        </button>
      </div>
    </div>
  );
}
