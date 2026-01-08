const { Client } = require('discord.js-selfbot-v13');
const client = new Client();
 
// Configuration (place all your channel IDs and messages here)
const config = {
  token: 'YOUR_USER_TOKEN', // Your user token
  channels: [
    'CHANNEL_ID_1', // First channel ID
    'CHANNEL_ID_2', // Second channel ID
  ],
  messages: [
    'Message for Channel 1', // Message for Channel 1
    'Message for Channel 2', // Message for Channel 2
  ],
};
 
// When the bot is ready, set an interval to send messages
client.on('ready', () => {
  console.log(`${client.user.tag} is online!`);
 
  // Send a message to the channels every 2.3 hours (2.3 * 60 * 60 * 1000 ms)
  setInterval(() => {
    config.channels.forEach((channelId, index) => {
      const channel = client.channels.cache.get(channelId);
      if (channel) {
        channel.send(config.messages[index]); // Send the corresponding message
      } else {
        console.log(`Channel with ID ${channelId} not found.`);
      }
    });
  }, 2.3 * 60 * 60 * 1000); // 2.3 hours
});
 
// Handle DM messages and send two responses with a 3-second delay between them
client.on('message', async (message) => {
  if (message.author.bot) return; // Ignore bot messages
 
  // Check if the message is in DM
  if (message.guild === null) {
    try {
      await message.reply('First response'); // First message
      setTimeout(async () => {
        await message.reply('Second response'); // Second message after 3 seconds
      }, 3000); // 3 seconds
    } catch (err) {
      console.error('Error replying to DM:', err);
    }
  }
});
 
// Log in with your Discord user token
client.login(config.token);
